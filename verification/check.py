#!/usr/bin/env python3
"""Sampled-charge affinities and wrapped Gaussian limit."""
from math import sqrt, exp, pi
from scipy.stats import hypergeom
import numpy as np

def affinity(n, m):
    k = n//4
    H = round(n**(2/3))
    t = np.arange(k+1)
    def law(b):
        weights = [w for w in range(n//2-H,n//2+H+1) if w%m==b]
        return np.mean([hypergeom.pmf(t,n,w,k) for w in weights],axis=0)
    p,q = law(0),law(m//2)
    assert abs(p.sum()-1)+abs(q.sum()-1)<1e-9
    return np.sqrt(p*q).sum()

def wrapped(c):
    v = .75
    x = (np.arange(2000)+.5)*c/2000
    def g(x):
        return sum(np.exp(-(x+c*j)**2/(2*v)) for j in range(-16,17))/sqrt(2*pi*v)
    return c*np.sqrt(g(x)*g(x-c/2)).mean()

for n in [400,1600]:
    print(n,affinity(n,round(3*sqrt(n))))
print("limiting affinity",wrapped(3))
assert abs(wrapped(3)-.96168769)<1e-6
assert wrapped(1)>.9999 and wrapped(20)<1e-5
