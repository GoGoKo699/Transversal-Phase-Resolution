# Phase residues and erased charge

Let W count excited qubits. An isometry V encodes one logical qubit into n physical qubits. Require

    exp(2πi W/m) V = exp(2πi b/m) V Z

for some b, with m even and 2 ≤ m ≤ 2n. The encoded zero and one lie on weights congruent respectively to b and b+m/2 modulo m. This single pulse need not give continuous covariance. Set k=⌊αn⌋ with 0 < α < 1/2 fixed. For every erased k-set E a decoder on its complement S may depend on E. It is a deterministic quantum channel.

Let F be the supremum over V of the minimum over E of the best squared Bell overlap after decoding half of an encoded Bell pair. In particular, perfect classical label recovery without coherence yields 1/2.

## Transition law

For m/√n → c strictly between zero and infinity, put σ²=(1−α)/(4α) and let φ be the centered normal density of variance σ². Write

    g_c(x) = Σ_{j in ℤ} φ(x+jc),
    A(c) = ∫ from 0 to c of √[g_c(x) g_c(x−c/2)] dx.

Then F → (1+A(c))/2. At c=0 the limit is 1. At c=∞ the limit is 1/2. The spacing m/2 separates the logical labels in total excitation number. Sampling k sites estimates that number to order √n. When more than one weight in each residue is populated, the estimate leaks a periodic rather than a single Gaussian pattern.

## Why erased states control the score

Write ψ_i=V i and ρ_i for its reduction to E. The diagonal terms in four times the Bell overlap each contribute at most one. Either off-diagonal term has absolute value at most

    ‖Tr_E |ψ₀⟩⟨ψ₁|‖₁ = f(ρ₀,ρ₁),

where f is root fidelity. The bound follows by applying the unital decoder adjoint to a matrix unit and using operator-norm contraction. The identity is the unitary variational formula for trace norm followed by Uhlmann’s theorem. Hence the score is at most (1+f)/2.

Conversely suppose the state on reference and erased system is close in trace norm to one with zero off-diagonal blocks and diagonal blocks ρ̃_i/2, both ρ̃_i diagonal in a common basis. Purify this ideal state by retaining the logical label in the decoded qubit and a coherent copy of the erased basis label in an auxiliary register. Its Bell overlap is exactly (1+f(ρ̃₀,ρ̃₁))/2. Uhlmann’s theorem gives an isometry from S to this purifying space, padded if necessary. The trace-norm error δ on reference and E costs at most O(√δ) in Bell overlap. This constructs a pattern-dependent decoder by a polar decomposition and discarding its workspace.

For an accepted branch required to recover a larger register exactly, see [Exact success is the common mass](heralding.md). The two tasks use different functionals of the same distributions.

[Continue to the proof](proof.md) · [Related work](../references/RELATED_WORK.md) · [Overview](../README.md)
