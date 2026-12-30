# Learning guide · How finely can a transversal rotation resolve a protected qubit?

## Bridge from the literature

Read [Mark M. Wilde, *From Classical to Quantum Shannon Theory*](https://arxiv.org/pdf/1106.1445v8), arXiv:1106.1445v8, §§5.1–5.2 and 9.1–9.5.

Read E as the environment and S as the accessible purification register. Use root fidelity f for the unsquared purification overlap, keeping the final channel score squared. The transition needs two further ideas beyond the purification results. A sampled charge determines a residue modulo the pulse period, and a random superposition across sectors hides all additional leakage simultaneously.

## From a probability distribution to an accepted operation

Use the same [Wilde text](https://arxiv.org/pdf/1106.1445), §§4.6, 5.3 and 9.1–9.2. Keep the success flag of the instrument in §4.6. On an accepted run the operation must be a scalar identity on the logical register. The two distributions must therefore contain a common subdistribution. Section 9.1 relates its largest possible mass to one minus total variation. Section 9.2 explains the square-root overlap used for the deterministic Bell score.

For example, with laws (0.8, 0.2) and (0.2, 0.8) the two minima sum to 0.4. The two geometric means sum to 0.8. A coherent dilation as in §5.3 helps explain why an accessible success flag gives no access to the lost string. The [joint proof](../science/heralding.md) shows when a physical decoder can attain the first number's analogue for many qubits.

## Map of the argument

Eleven steps connect the single-site pulse to the score on an erased subsystem. The remaining steps treat the statistical obstruction and the encoder that attains it. The prerequisite column gives the preceding step in a cumulative route. The linked questions point to the relevant scientific account. The closing steps combine the separate estimates into the physical conclusion.

### Background and preliminaries

| ID | Question | Understanding target and connection | Builds on |
|---|---|---|---|
| M01 | [What is the physical generator?](../science/model.md) | Add excitation projectors into W. | Source bridge |
| M02 | [Which phase is unobservable?](../science/model.md) | Absorb the common eigenphase into b. | M01 |
| M03 | [Why is m even?](../science/model.md) | Locate two residues differing by a logical sign. | M02 |
| M04 | [Which symmetry is required?](../science/model.md) | Restrict the condition to a single pulse. | M03 |
| M05 | [What disappears?](../science/model.md) | Split an erased set E from surviving S. | M04 |
| M06 | [Who knows the pattern?](../science/model.md) | Permit a separate deterministic decoder per E. | M05 |
| M07 | [Which score is used?](../science/model.md) | Compare half a Bell pair with an [exact accepted instrument](../science/heralding.md). | M06 |
| M08 | [Why does coherence matter?](../science/model.md) | Compute the score for a classical label channel. | M07 |
| M09 | [What can E learn?](../science/model.md) | Express remaining coherence by root fidelity. | M08 |
| M10 | [When can a decoder attain this?](../science/model.md) | Purify a diagonal complementary state. | M09 |
| M11 | [What is the central competition?](../science/model.md) | Compare residue spacing with sampling uncertainty. | M10 |

### Narrative and innovation

| ID | Question | Understanding target and connection | Builds on |
|---|---|---|---|
| M12 | [Why average the locations?](../science/proof.md) | Bound the minimum by a mean with a tractable sampling law. | M11 |
| M13 | [How does T behave?](../science/proof.md) | Compute its conditional mean and finite-population correction. | M12 |
| M14 | [What if the spacing is huge?](../science/proof.md) | Bound nearest-label error by the second moment. | M13 |
| M15 | [Which code retains a classical bit?](../science/proof.md) | Compare the vacuum with a Dicke vector. | M14 |
| M16 | [How can all weight fractions be compared?](../science/proof.md) | Add noise using an observed fraction. | M15 |
| M17 | [What occurs at extreme weights?](../science/proof.md) | Use vanishing sampling variance at the endpoints. | M16 |
| M18 | [Where does wrapping enter?](../science/proof.md) | Map the noisy estimate to a circle. | M17 |
| M19 | [How is affinity bounded under weak limits?](../science/proof.md) | Coarse-grain into finite intervals. Repeat with the smaller cell probabilities for [common mass](../science/heralding.md). | M18 |
| M20 | [Why equal weight per sector?](../science/proof.md) | Prevent the sector dimensions from shaping the envelope. | M19 |
| M21 | [What is the mean environment?](../science/proof.md) | Average each random vector within its sector. | M20 |
| M22 | [How large are the fluctuations?](../science/proof.md) | Evaluate the two partial-trace second moments. | M21 |
| M23 | [Why lose less than half?](../science/proof.md) | Compare trace-norm dimension cost with sphere dimension. | M22 |
| M24 | [How does one code serve all patterns?](../science/proof.md) | Combine conditional concentration with a union bound. For [heralding](../science/heralding.md) identify why every passive column matters. | M23 |
| M25 | [What is the local limit law?](../science/proof.md) | Expand the hypergeometric entropy ratio near its peak. | M24 |
| M26 | [How can tails be removed?](../science/proof.md) | Use uniform second moments before mixing the weights. | M25 |
| M27 | [Which edge terms survive?](../science/proof.md) | Count the outer strips of the central interval. | M26 |
| M28 | [How is periodic affinity attained?](../science/proof.md) | Average the square-root product over many periods. Check the [minimum instead](../science/heralding.md) for exact recovery. | M27 |
| M29 | [What happens for dense residues?](../science/proof.md) | Apply uniform Gaussian Riemann sums. | M28 |
| M30 | [What fixes the transition?](../science/proof.md) | Compare deterministic fidelity with [exact success](../science/heralding.md) at quarter loss. Identify the role of the full matrix estimate. | M29 |

[Overview](../README.md) · [Bibliography](../references/RELATED_WORK.md) · [Worked check](../verification/check.py)
