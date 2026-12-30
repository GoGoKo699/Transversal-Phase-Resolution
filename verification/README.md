# Reproduce the finite checks

Use Python 3.10 or later from the repository root. Install numpy, scipy in the active Python environment.

~~~sh
python3 verification/check.py
~~~

The script enumerates all three-site cuts of a 13-bit string at every weight and checks the count probabilities by integer arithmetic. It compares flat hypergeometric mixtures at n = 400, 1600 and 6400 with the limiting spatial integrals. These finite windows contain few periods, so their edges matter. The printed count overlaps are neither finite code guarantees nor estimates of the finite optimum.

At quarter loss and scaled period three, numerical integration of the smaller density must agree with the first two odd Fourier terms to within 10⁻¹². The analytic series remainder is below 4 × 10⁻¹⁹. The [heralded proof](../science/heralding.md) gives the exact formula. The [separate matrix test](https://github.com/GoGoKo699/Transversal-Rotation-Erasure/blob/67cd47755329a835de315ae36a151d1fe787e3cc/verification/pulse.py) exercises the physical filter on all 55 two-site losses of an 11-qubit code.

The [executable checks](check.py) test finite cases. The [proof](../science/proof.md) supplies the general argument. See the [overview](../README.md) for the physical scope.
