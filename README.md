# How finely can a transversal rotation resolve a protected qubit?

**A common phase pulse can implement an exact logical Z even as the code corrects a fixed fraction of erasures.** How small can that pulse be? For angle 2π/m the change occurs when m is of order √n.

| Even m between 2 and 2n, one logical qubit | Optimal worst-pattern Bell fidelity in the limit |
|---|---|
| m/√n → 0 | 1 |
| m/√n → c in (0,∞) | Half of one plus a wrapped Gaussian affinity |
| m/√n → ∞ | ½ |

A fixed positive fraction below half the n sites can be erased and their locations are reported. The encoder distributes amplitude over many excitation counts with the same phase under the pulse. A single pair of sharp counts can give a misleading prediction at the transition. The construction uses large collective isometries with no efficiency guarantee.

## What if success must be exact?

With one active qubit and ⌊n/4⌋ passive qubits, the same pulse must leave all passive data intact. After any flagged quarter loss, the decoder may declare failure. At m/√n → 3 the best guaranteed probability of recovering **everything exactly** tends to **0.7542327266**. For comparison, the one-qubit deterministic Bell fidelity above tends to 0.9808438463.

The [heralded theorem](science/heralding.md) uses the area common to two wrapped densities. [Transversal Rotation Erasure](https://github.com/GoGoKo699/Transversal-Rotation-Erasure) shows how to realize it with a coherent filter on the survivors. Its full matrix bound also covers a growing passive register whenever the total number of logical qubits stays a diverging number below n minus twice the loss count.

## Read the argument

- [Phase residues and erased charge](science/model.md)
- [Sampling bounds and a code with many charge sectors](science/proof.md)
- [Learning guide and 30 milestones](learning/README.md)
- [Related work and bibliography](references/RELATED_WORK.md)
- [Reading routes for language models](llms.txt)

## Reproduce the example

Use Python 3.10 or later with NumPy and SciPy. From the repository root run

~~~sh
python3 verification/check.py
~~~

The [checks](verification/README.md) compare finite count laws with both wrapped integrals and an independent Fourier evaluation. They do not sample the large code isometries.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
