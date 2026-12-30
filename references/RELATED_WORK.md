# Related work · How finely can a transversal rotation resolve a protected qubit?

## Starting point

[Mark M. Wilde, *From Classical to Quantum Shannon Theory*](https://arxiv.org/pdf/1106.1445v8), arXiv:1106.1445v8, §§5.1–5.2 and 9.1–9.5. [Source bridge](../learning/README.md).

## Scientific references and distinctions

- L. Kong and Z.-W. Liu, [Charge-conserving unitaries typically generate optimal covariant quantum error-correcting codes](https://arxiv.org/abs/2102.11835). Haar randomness within charge sectors is a common ingredient. Here a single finite pulse permits coherent occupation of multiple congruent charges.
- arXiv:2612.16341, [Structure theorem and angle bound for transversal gates of quantum codes](https://arxiv.org/abs/2612.16341). Exact distance and total rotation angle constrain transversal gates. This calculation asks for approximate recovery under extensive flagged loss.
- M. Ledoux, [The Concentration of Measure Phenomenon](https://perso.math.univ-toulouse.fr/ledoux/books/). The spherical concentration inequality controls simultaneous deviations. The sector moment calculation is included in the proof.

## Exact heralding

- R. Kukulski, Ł. Pawela and Z. Puchała, [*On the probabilistic quantum error correction*](https://arxiv.org/abs/2206.05232), Theorem 1. This supplies the probabilistic correction framework. The [Gram formulation](https://github.com/GoGoKo699/Covariant-Erasure-Yield/blob/8e461009759ff478ee8a844199c857bb4a66d876/science/exact_recovery.md) makes the survivor contraction explicit.
- [Transversal Rotation Erasure](https://github.com/GoGoKo699/Transversal-Rotation-Erasure/blob/67cd47755329a835de315ae36a151d1fe787e3cc/science/pulse.md) proves simultaneous relative control with a passive register when a column occupies several weight blocks. The [common-mass theorem](../science/heralding.md) here supplies the statistical upper bound and evaluates the matching limit.
- [Wilde](https://arxiv.org/abs/1106.1445v8), §§4.6, 5.3 and 9.1–9.2, covers quantum instruments, coherent recording and distinguishability.

[Structured bibliography](sources.json) · [Statement](../science/model.md) · [Proof](../science/proof.md)
