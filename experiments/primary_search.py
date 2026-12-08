"""Trust-region search for the joint primary fit, with exact rescoring after each proposal."""
import json
import numpy as np
from scipy.optimize import minimize, minimize_scalar

from experiments.primary_joint import arguments, JointLikelihood, OutsideDomain, START, start


def calibration_profile(fit, prediction, seed):
    """Test both sides of every SimAll gain step and smooth stationary candidates."""
    return profile_stepped_gain(prediction[641:669], len(fit.cmb.low_ee),
                                lambda gain: fit.scores(prediction, gain).sum(), seed)


def profile_stepped_gain(unscaled_ee, table_rows, objective, seed):
    """Test both interiors and boundaries in the exact native SimAll calibration."""
    low, high = .97, 1.03
    ee = unscaled_ee / .0001
    edges = [low, high, seed]
    for amplitude in ee:
        levels = np.arange(max(1, int(np.ceil(amplitude/high**2))),
                           min(table_rows, int(amplitude/low**2))+1)
        edges.extend(np.sqrt(amplitude/levels))
    edges = np.unique(np.clip(edges,low,high))
    # Rounding at a mathematical boundary can select either native table row.
    # Probe both interiors as well as the exactly representable boundary.
    offset = np.minimum(np.diff(edges)*.25, 8*np.spacing(edges[:-1]))
    samples = np.unique(np.r_[edges, edges[:-1]+offset, edges[1:]-offset,
                              .5*(edges[1:]+edges[:-1])])
    scores = np.array([objective(g) for g in samples])
    best = samples[np.argmin(scores)]
    # Within each open SimAll interval the remaining terms are smooth. Check
    # the interiors nearest the best sampled values; this is a numerical profile.
    for j in np.unique(np.clip(np.searchsorted(edges,samples[np.argsort(scores)[:12]])-1,
                               0,len(edges)-2)):
        result = minimize_scalar(objective,bounds=(edges[j],edges[j+1]),method="bounded",
                                 options={"xatol":1.e-12})
        if result.fun < objective(best):
            best = result.x
    return best


def search(fit, model, initial, iterations, radius, profile_gain=True, centered=False):
    point = np.array(initial)
    scales = np.array([.006,.00015,.0013,.014,.005,.008]
                      + {"vacuum":[],"lapse":[.08,.8],"induced":[.08],"cpl":[.12,.4]}[model]+[.0025])
    if fit.acoustic:
        scales[0] = .00035
    bounds = np.array(fit.parameter_box(model)+[(.97,1.03)])
    vector, info = fit.theory(model, point[:-1])
    if profile_gain:
        point[-1] = calibration_profile(fit,vector,point[-1])
    blocks = fit.scores(vector,point[-1])

    def record(iteration):
        print(json.dumps(dict(model=model,iteration=iteration,params=[info[5],*point[1:]],
                              acoustic_input=point[0] if fit.acoustic else None,
                              blocks=blocks.tolist(),total=float(blocks.sum()),radius=radius,
                              derived=list(map(float,info)))),flush=True)
    record(0)
    for iteration in range(1,iterations+1):
        lo, hi = (bounds-point[:,None]).T/scales
        # The approximate model interpolates observable vectors, never likelihood scores.
        # One-sided differences stay inside the box including a best-fit kappa on its ceiling.
        slopes = []
        for axis in range(len(point)-1):
            step = .18 if hi[axis] >= .18 else -.18
            axis_slopes = []
            for factor in (1.,-1.,.25,-.25):
                trial = point.copy()
                trial[axis] += step*factor*scales[axis]
                try:
                    shifted,_ = fit.theory(model,trial[:-1])
                except OutsideDomain:
                    continue
                axis_slopes.append((shifted-vector)/(step*factor))
                if not centered or abs(factor) < 1 or len(axis_slopes) == 2:
                    break
                if not lo[axis] <= -step*factor <= hi[axis]:
                    break
            if not axis_slopes:
                raise RuntimeError(f"Cannot form feasible response for axis {axis}")
            slopes.append(np.mean(axis_slopes,axis=0))
        jac = np.array(slopes)
        limits = list(zip(np.maximum(-radius,lo),np.minimum(radius,hi)))

        def predicted(delta,smooth):
            theory = vector+delta[:-1]@jac
            gain = point[-1]+scales[-1]*delta[-1]
            return fit.scores(theory,gain,smooth=smooth).sum()

        origin = np.zeros(len(point))
        result = minimize(lambda d: predicted(d,True), origin, bounds=limits, method="SLSQP",
                          options={"maxiter":100,"ftol":1e-8,"eps":2e-6})
        if not np.isfinite(result.fun):
            raise RuntimeError("Invalid smooth proposal")
        # The native EE staircase has a discontinuous likelihood. Test a second
        # local proposal directly on it; only a true Boltzmann evaluation can win.
        direct = minimize(lambda d: predicted(d,False),result.x,bounds=limits,method="Powell",
                          options={"maxiter":5,"xtol":.001,"ftol":1e-6})
        best = (blocks.sum(), point, vector, info, blocks)
        directions = [result.x,direct.x,.5*result.x]
        if centered:
            directions.extend([.25*result.x, .125*result.x])
        for delta in directions:
            candidate = np.clip(point+scales*delta,*bounds.T)
            try:
                actual, derived = fit.theory(model,candidate[:-1])
            except OutsideDomain:
                continue
            if profile_gain:
                candidate[-1] = calibration_profile(fit,actual,candidate[-1])
            score = fit.scores(actual,candidate[-1])
            if score.sum() < best[0]:
                best = (score.sum(),candidate,actual,derived,score)
        gain = blocks.sum()-best[0]
        _,point,vector,info,blocks = best
        if gain < .05:
            radius = max(.04,.5*radius)
        record(iteration)


def direct_search(fit, model, initial, evaluations):
    """Derivative-free cross-check of a local fit using actual spectra at every point."""
    initial = np.array(initial,dtype=float)
    best = [np.inf]
    intervals = np.array(fit.parameter_box(model))
    scale = np.array([.004,.00012,.0008,.012,.004,.006]
                     + {"vacuum":[],"lapse":[.04,.5],"induced":[.04],"cpl":[.06,.22]}[model])
    if fit.acoustic:
        scale[0] = .00035
    bounds = (intervals-initial[:-1,None])/scale[:,None]
    def objective(delta):
        pars = np.clip(initial[:-1]+delta*scale,*intervals.T)
        try:
            vector, info = fit.theory(model,pars)
        except OutsideDomain:
            return 1e8
        gain = calibration_profile(fit,vector,initial[-1])
        blocks = fit.scores(vector,gain)
        total = float(blocks.sum())
        if total < best[0]:
            best[0] = total
            print(json.dumps(dict(model=model,total=total,params=[info[5],*pars[1:],gain],
                                  blocks=list(blocks),derived=list(info))),flush=True)
        return total
    result = minimize(objective,np.zeros(len(scale)),method="COBYQA",bounds=bounds,
                      options={"initial_tr_radius":.15,"final_tr_radius":.005,
                               "maxfev":evaluations})
    print("direct search",result.nfev,result.message,flush=True)


if __name__ == "__main__":
    parser = arguments()
    parser.add_argument("model",choices=START)
    parser.add_argument("--iterations",type=int,default=5)
    parser.add_argument("--radius",type=float,default=2.)
    parser.add_argument("--initial",type=float,nargs="+")
    parser.add_argument("--direct-evaluations",type=int,default=0)
    chart = parser.add_mutually_exclusive_group()
    chart.add_argument("--acoustic",action="store_true",help="shoot for the peak scale instead of varying h directly")
    chart.add_argument("--initial-theta",type=float,help="start from a specified acoustic scale in the shooting chart")
    parser.add_argument("--centered",action="store_true",help="use paired spectral derivatives inside the box")
    parser.add_argument("--joint-gain",action="store_true",
                        help="replay the initial simultaneous gain proposals without a step scan")
    args = parser.parse_args()
    fit = JointLikelihood(args.binary,args.planck,args.supernova,refined=args.refined,linear=args.linear,free_lowz=args.free_lowz)
    initial = args.initial if args.initial else [*start(args.model),1.]
    if args.initial_theta is not None:
        fit.acoustic = True
        initial[0] = args.initial_theta
    elif args.acoustic:
        # The CLI and the archived checkpoints always use physical h. Change
        # coordinates only inside the optimizer, keeping the same likelihood.
        _, info = fit.theory(args.model,initial[:-1])
        initial[0] = info[-1]
        fit.acoustic = True
    if args.direct_evaluations:
        direct_search(fit,args.model,initial,args.direct_evaluations)
    else:
        search(fit,args.model,initial,args.iterations,args.radius,not args.joint_gain,args.centered)
