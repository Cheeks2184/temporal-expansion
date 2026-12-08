"""Conditional DESI LRG1 growth resolution, using covariance only."""
from hashlib import sha256
from pathlib import Path

import numpy as np

from experiments.five_year_distances import distances

RELEASE = Path(__file__).resolve().parents[1]/"data"/"desi-lrg1"
HASHES = {"c": "bf78737a45e305123d7082f29d53ec6114af300756f571dd2f9fbc243eb0fe08",
          "a": "479f09b9dfc76388fdcfe4096671086ac4d06e275850e6f2d27c6ccc1da1641a"}


def dilations():
    z = np.array([.51])
    fid = distances("vacuum", [.6736, .02237, .1200, []], z)[0]
    result = {}
    for name, par in (("vacuum", [.68316567, .0225157584, .117866435, []]),
                      ("lapse", [.66824149, .0225531783, .1174184, [.61795352, 6.]])):
        transverse, radial, iso = distances(name, par, z)[0]/fid
        result[name] = np.array([iso, radial/transverse])
    return result


def resolution(option, growth, delta_b):
    path = RELEASE / f"option-{option}.npy"
    if sha256(path.read_bytes()).hexdigest() != HASHES[option]:
        raise ValueError("DESI covariance file changed")
    cov = np.load(path, allow_pickle=False)
    corr = cov/np.sqrt(np.outer(cov.diagonal(),cov.diagonal()))
    # Figure 1 labels the df/BAO and dm/BAO pairs. The ordered pairs
    # distinguish the third and fourth array entries without measurement means.
    np.testing.assert_array_equal(np.round(corr[2:4,4:],2), [[.05,-.09],[-.01,-.07]])
    sub = cov[np.ix_([growth,4,5], [growth,4,5])]
    np.testing.assert_allclose(sub,sub.T,atol=1e-15,rtol=0)
    np.linalg.cholesky(sub)
    slope = np.linalg.solve(sub[1:,1:],sub[1:,0])
    sigma = np.sqrt(sub[0,0] - sub[0,1:] @ slope)
    offset = slope @ delta_b
    return sigma, offset, offset-2*sigma, offset+2*sigma, (.05+abs(offset))/sigma


if __name__ == "__main__":
    coords = dilations()
    print("q_iso, q_ap", coords)
    for option in ("c","a"):
        for name, index in (("Figure 1 growth",2), ("text-order control",3)):
            stats = resolution(option,index,coords["lapse"]-coords["vacuum"])
            print(option, name, "conditional sigma, shift, two-sigma edges, envelope max:", *stats)
