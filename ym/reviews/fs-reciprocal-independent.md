# First reciprocals and comparison at small bare coupling

**Independent review, 22 December 2026.** I examined R4, T1 and T2 in [the comment](../critique/faizal-shabir/paper.tex) at `0ab5606ad8779ec72bedc52aea87b9c046cd0b26`. **Both proposed bounds hold** for arbitrary sequences under the local numerical hypotheses. The finite-horizon version has an endpoint term. This is a mathematical review only, without Lean replay.

## Proof

Use R4's $t,s,A,R$ with $aR^2\le1$. Shrink the bare threshold so $z/2\le x_0$, $k_0\le x_0$ and $V_0=x_0+A k_0\le 2z\le R$. All choices depend only on $a,q,C,D,F,\rho$. At an input with $0\le k\le x$, $x>0$ and $V\le R$, the local bounds give

$$
0\le k_+\le tk,\qquad |r|\le C(x^5+2xk),\qquad
x_+\ge sx,\qquad V_+\le V-(a/2)x^3,
\quad r=x_+-x+ax^3 .
$$

Indeed $CR^2\le a/2$, $(3a/2)R^2+2CR\le1-s$ and $A(1-t)=2C$. Since $t<s$, induction keeps each input in the box and proves strict positivity of $x$ before any division. The activity may vanish, and $x$ need not decrease. Thus

$$
\sum x_n^3\le 4z/a,\qquad
\sum k_n\le Dz^2/(1-t),\qquad
\sum k_n/x_n\le 2Dz/(1-t/s).
$$

The last estimate uses contraction of $k/x$ from the first step. Waiting for $k\le x^4$ would introduce a start-dependent transient.

For $u=1/x$, exact subtraction gives

$$
e=u_+-u-ax=\frac{a^2x^5-(1+ax^2)r}{xx_+},
\qquad |e|\le s^{-1}\big((a^2+2C)x^3+4Ck/x\big).
$$

Hence $\sum |e_n|\le Ez$ with $E=s^{-1}(4(a^2+2C)/a+8CD/(1-t/s))$. Also $|u_0-1/z|\le 2Fz$. Apply the same argument to $v=1/y$ with errors $f_n$ and bare start $w$.

Put $d_n=|u_n-v_n|$. Since $x-y=-xy(u-v)$ and $0\le1-axy\le1$, the reverse triangle inequality gives

$$
\left|d_{n+1}-d_n+a|x_n-y_n|\right|\le |e_n|+|f_n|.
$$

This allows arbitrary crossings, including equality at isolated steps. Summing over $0\le n<N$ yields

$$
\left|a\sum_{n<N}|x_n-y_n|+d_N-|1/z-1/w|\right|
\le (E+2F)(z+w). \tag{1}
$$

This proof works on each finite row through step $N$ without any continuation. On infinite rows the nonnegative partial sums are bounded by (1). The signed one-step defects are absolutely summable, so $d_N$ has a limit. A positive limit contradicts $\sum |x_n-y_n|=\sum x_ny_n d_n<\infty$ since R4 gives $nx_ny_n\to 1/(2a)$ for each fixed pair. Thus $d_N\to0$. Take $C_*=\max(E+2F,D/(1-t))$ for both claims. No uniform leading asymptotic was used.

The error order is sharp in general. Take equal bare starts, zero activities, Euler steps and $y_n=x_{n+1}$ with $x_0=z$ and $F=a$. The scalar sum telescopes to $z$.

## What (10.59) recovers

For a sequence of infinite pairs satisfying these hypotheses with $z,w\to0$, the scalar totals tend to zero exactly when $|z-w|/(zw)\to0$. Equivalently the scalar series have uniformly vanishing tails over the sequence. Indeed each fixed prefix tends to zero by $x_n\le2z$, $y_n\le2w$, and in the converse direction finitely many earlier pairs have summable tails. In T1, $z=1/m$, $w=1/\sqrt{m^2+m}$ give reciprocal separation tending to $1/2$. As $a=1/2$, the total tends to **one**, consistent with the escaping block. On prescribed finite rows only the upper bound follows after discarding $d_N$. Even the first $m$ terms of T1 sum to at most $1/m$.

With common activity norms and (10.58) uniform over all compared steps and pairs, every partial or tail sum of kernel differences is bounded by

$$
L\left(\frac{|1/z-1/w|+C_*(z+w)}a+C_*(z^2+w^2)\right).
$$

Thus reciprocal matching suffices uniformly in the available horizon, including equal or cubically matched starts. It is necessary for the full scalar sum to vanish, and for a guarantee over all numerical Lipschitz responses (take the scalar projection). A particular kernel may be constant. [Faizal–Shabir v1](https://arxiv.org/abs/2606.19362v1), (10.44)–(10.45), control entry relative to one bare coupling. They do not match two bare couplings or establish the joint chart, direction and homogeneous estimates (10.65)–(10.66) for the proposed pair. The additive activity bound after (10.59) remains insufficient.

**Physical time.** Even a vanishing full kernel sum leaves the time-one question open. In T2 take $z=w=2^{-m/2}$, identical Euler couplings, $\tau_{m,n}=2^{-m-n}$ and scalar activities $k_n=\tau_{m,n}$, $l_n=2\tau_{m,n}$. R4 holds for large $m$ with $q=1/2$, $D=2$, $C=F=0$. The common response $P(k)=\operatorname{diag}(1,e^{-k})$ is 1-Lipschitz for $k\ge0$. The sum is at most $2z^2$, yet the $2^{m+n}$-th powers give T2's correlations $e^{-1}$ and $e^{-2}$. Comparing fixed physical time requires control of repeated steps, states and observables. This numerical test says nothing about a Yang–Mills spectrum.

## Prior art checked

[Liu §§5–6](https://doi.org/10.5281/zenodo.23850671) already gives the square-sum, activity and finite-telescope objections. I could not locate the companion manuscript cited there as [16]. [Shabir–Gunara–Faizal v1](https://arxiv.org/abs/2612.30552v1), Theorem I.17 and Lemma I.29, especially (I.148)–(I.161), give related single-flow asymptotics and a uniform inverse-square comparison with common terminal coupling and derivative bounds. Corollary I.34 separates coordinate control from a physical gap with independently assigned Hamiltonians. [Bauerschmidt–Brydges–Slade, Lemma 2.3](https://personal.math.ubc.ca/~slade/rg-flow.pdf) gives initial-data sensitivity for a quadratic reference flow. I found no statement of (1) in these sources. No priority claim is warranted.
