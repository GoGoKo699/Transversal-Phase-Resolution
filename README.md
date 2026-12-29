# How finely can a transversal rotation resolve a protected qubit?

**A common phase pulse can implement an exact logical Z even as the code corrects a fixed fraction of erasures.** How small can that pulse be? For angle 2π/m the change occurs when m is of order √n.

| Even m between 2 and 2n | Optimal worst-pattern Bell fidelity in the limit |
|---|---|
| m/√n → 0 | 1 |
| m/√n → c in (0,∞) | Half of one plus a wrapped Gaussian affinity |
| m/√n → ∞ | ½ |

A fixed positive fraction below half the n sites can be erased and their locations are reported. The encoder distributes amplitude over many excitation counts with the same phase under the pulse. A single pair of sharp counts can give a misleading prediction at the transition. The construction uses large collective isometries with no efficiency guarantee.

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

At α=¼ and c=3 the limiting affinity is approximately 0.961688. The script compares finite mixtures with this integral. It does not sample the much larger code isometries.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
