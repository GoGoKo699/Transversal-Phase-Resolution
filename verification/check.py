#!/usr/bin/env python3
"""Compare wrapped common mass, affinity and finite count laws."""
from itertools import combinations
from math import comb, exp, isqrt, pi, sqrt

import numpy as np
from scipy.integrate import quad
from scipy.stats import hypergeom


def require(ok, label):
    if not ok:
        raise AssertionError(label)


def scores(p, q):
    return np.minimum(p, q).sum(), np.sqrt(p*q).sum()


def mixtures(n, m):
    k = n//4
    half_width = int(np.cbrt(n*n))
    while (half_width+1)**3 <= n*n:
        half_width += 1
    while half_width**3 > n*n:
        half_width -= 1
    t = np.arange(k+1)

    def law(b):
        weights = [w for w in range(n+1)
                   if abs(2*w-n) <= 2*half_width and w % m == b]
        return np.mean([hypergeom.pmf(t, n, w, k) for w in weights], axis=0)

    p, q = law(0), law(m//2)
    require(abs(p.sum()-1)+abs(q.sum()-1) < 1e-9, "probability mass")
    overlap, affinity = scores(p, q)
    require(abs(overlap + np.abs(p-q).sum()/2 - 1) < 1e-9, "total variation")
    require(0 <= overlap <= affinity <= 1+1e-9, "score ordering")
    return overlap, affinity


def count_test():
    # Fix one physical string. Enumerate cuts, independently of the formula.
    n, k = 13, 3
    cuts = list(combinations(range(n), k))
    for w in range(n+1):
        counts = np.bincount([sum(x < w for x in cut) for cut in cuts], minlength=k+1)
        for j, count in enumerate(counts):
            require(count*comb(n, w) == len(cuts)*comb(k, j)*comb(n-k, w-j)
                    if 0 <= w-j <= n-k else count == 0, "cut average")


def wrapped(c):
    # Integrate the spatial sum without assuming the sign of the difference.
    v = .75
    bound = 2 + int(12/c)

    def g(x):
        return sum(exp(-(x+c*j)**2/(2*v))
                   for j in range(-bound, bound+1))/sqrt(2*pi*v)

    def integral(f):
        return quad(f, 0, c, points=[c/4, 3*c/4], epsabs=1e-13, epsrel=1e-13)[0]

    require(abs(integral(g)-1) < 1e-12, "wrapped normalization")
    return (integral(lambda x: min(g(x), g(x-c/2))),
            integral(lambda x: sqrt(g(x)*g(x-c/2))))


if __name__ == "__main__":
    count_test()
    print("n    m    count overlap    count affinity")
    for n in (400, 1600, 6400):
        m = 3*isqrt(n)
        common, affinity = mixtures(n, m)
        print(f"{n:4} {m:4}  {common:.10f}     {affinity:.10f}")
    common, affinity = wrapped(3)
    q = exp(-pi*pi/6)
    fourier = 1-4*(q-q**9/3)/pi
    require(abs(common-fourier) < 1e-12, "spatial integral vs odd harmonics")
    require(abs(affinity-.96168769) < 1e-6, "affinity")
    require(wrapped(1)[1] > .9999 and wrapped(20)[1] < 1e-5, "outer regimes")
    print(f"wrapped common mass {common:.15f}")
    print(f"wrapped affinity {affinity:.12f}, Bell fidelity {(1+affinity)/2:.12f}")
