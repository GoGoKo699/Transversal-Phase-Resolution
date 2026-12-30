# Exact success is the common mass

Suppose the decoder can reject a run. On every accepted run it must return the active qubit and **all** passive qubits exactly, even if the whole input is entangled with a reference. This changes the operational meaning of the wrapped charge distributions in the [Bell fidelity problem](model.md).

## Theorem

Use $`n`$ qubits, $`t=\lfloor\alpha n\rfloor`$ erasures with $`0\lt\alpha\lt1/2`$, and $`K`$ logical qubits including one active qubit. Set $`L=\mathbb C^2\otimes P`$, where $`P`$ is the passive space of dimension $`2^{K-1}`$. A fixed isometry must satisfy

```math
e^{2\pi iW/m}V=e^{2\pi ib/m}V(Z\otimes I_P)
```

for an integer offset $`b`$. Here $`W`$ counts ones and $`m`$ is even. Only the receiver learns which $`t`$ sites were lost. The code has no other transmitted systems, preshared entanglement or feedback. For every loss set $`E`$ the trace-nonincreasing accepted operation on the survivors must satisfy

```math
\mathcal R_E^{\mathrm{acc}}(\mathrm{Tr}_E V\rho V^\dagger)=p_E\rho .
```

This linear identity includes external references. Applied after the pulse it returns the logically rotated data. Optimize the minimum of $`p_E`$ over cuts, allowing arbitrary joint decoders.

Let $`m/\sqrt n\to c\in(0,\infty)`$ and $`n-2t-K\to\infty`$. Write $`g_c`$ for the periodization of a normal density of variance $`\sigma^2=(1-\alpha)/(4\alpha)`$. Then the optimal worst-case success obeys

```math
p^\star\longrightarrow
C_\alpha(c)=\int_0^c\min\{g_c(x),g_c(x-c/2)\}\,dx.
```

The upper bound holds for any feasible register size. The lower bound uses dense random isometries and exact contractions. The sufficient gap condition leaves bounded gaps open.

## Why any encoder must leave common mass

For one cut expand the isometry as $`V=\sum_e A_e\otimes |e\rangle`$ in lost computational strings, with $`A_e`$ mapping the logical register to the survivors. Let $`T`$ have columns $`A_e|i,a\rangle`$ for active label $`i`$, passive basis index $`a`$ and erased string $`e`$. The [exact filter criterion](https://github.com/GoGoKo699/Transversal-Rotation-Erasure/blob/38d3fafb07f18d3bd60ab639f42e68cb6a786ab8/science/filter.md) gives

```math
T^\dagger T\succeq I_L\otimes X_E,\qquad
X_E\succeq0,\qquad \mathrm{Tr}\,X_E=p_E .
```

Indeed every accepted Kraus operator composed with each $`A_e`$ must be a scalar identity, by the rank-one Choi matrix of the identity channel. The scalar arrays give $`X_E`$ by taking their Gram matrix.

Fix **one common** passive basis vector for the two active labels. The diagonal entry $`(X_E)_{ee}`$ is bounded by the probability of string $`e`$ for either input. Sum over strings of weight $`j`$ and average over uniform cuts. This yields a common subdistribution of mass $`\mathbb E_E p_E\ge\min_E p_E`$. Each dominating distribution is a mixture of

```math
H_w(j)=\binom tj\binom{n-t}{w-j}\big/\binom nw,
```

over weights $`w\equiv b+im/2\pmod m`$. Averaging the locations gives this hypergeometric law for every string of weight $`w`$, irrespective of the amplitudes. No symmetry of the code is assumed.

For either mixture put $`q=j/t`$ and, with independent standard normal $`Z_0`$, process the count into a point of the unit circle,

```math
U=\frac{nq-b+\sqrt{n(1-\alpha)/\alpha}\,(q-1/2)Z_0}{m}
\pmod 1.
```

This randomization is solely a converse test. It preserves the common subdistribution and its mass. Along any sequence $`w/n\to p`$ the centered error $`(nq-w)/\sqrt n`$ is asymptotically normal of variance $`(1-\alpha)p(1-p)/\alpha`$ in the interior, by the [sampling expansion](proof.md#evaluating-the-mixtures). At the endpoints it tends to zero by the variance formula. Since $`q\to p`$ in probability, the added term brings the total variance on this scale to $`\sigma^2`$ at every limit point. The residue fixes the center on the circle.

For any fixed finite interval partition, cell probabilities converge uniformly over admissible weights. Otherwise a violating subsequence has a further subsequence with converging weight fraction, and the limiting Gaussian gives no mass to cell boundaries. Arbitrary mixtures therefore have the same two wrapped limits. The common mass is bounded above by the sum of the smaller probabilities on each cell. First take the limit superior, then refine the partition. Continuity gives $`C_\alpha(c)`$. This argument requires only weak convergence of the processed laws.

## Why the bound can be reached

Take $`b=0`$ and the flat superpositions of allowed weights from a central window of half-width $`H`$. Let $`p_i(j)`$ be the equal mixture of $`H_w(j)`$ over the window in residue $`im/2`$. [Transversal Rotation Erasure](https://github.com/GoGoKo699/Transversal-Rotation-Erasure/blob/67cd47755329a835de315ae36a151d1fe787e3cc/science/pulse.md) proves that one encoder simultaneously achieves, for every cut,

```math
p_E\ge (1-o(1))\sum_j\min\{p_0(j),p_1(j)\}-o(1).
```

The proof puts a random isometry for the entire passive register in each occupied weight space. In rows of survivor weight $`r`$, a column for lost string $`e`$ can use only weight $`r+|e|`$. Bound the full Gram contribution there, including rejected columns, and sum the positive estimates on the common column space. A column can occur in multiple row blocks. For retained strings take the minimum across active labels **after** this sum and divide by $`\binom t{|e|}`$ to get the common weight per string, up to a vanishing relative discount. With these weights in $`X_E`$, the contraction $`(I_L\otimes\sqrt{X_E})T^+`$ acts on survivors alone. This step protects superpositions and needs no measurement of a lost string. A bound on diagonal probabilities alone would be insufficient.

For clarity, the [mixture approximation](proof.md#evaluating-the-mixtures) applies for any $`\sqrt n\ll H\ll n`$ used in that construction. The variance is uniformly central and for each fixed $`R`$ the edge mass is $`O((R\sqrt n+m)/H)`$. Put $`\alpha_n=t/n`$, $`c_n=m/\sqrt n`$ and $`y=j/\alpha_n`$. On $`|y-n/2|\le H`$, replace $`p_i(j)`$ by

```math
\frac{c_n}{2H\alpha_n}\,
g_{c_n}\!\left(\frac{y-im/2}{\sqrt n}\right)
```

and use zero outside. The total absolute error is $`o(1)`$ for each label. The error in a minimum is at most the sum of the two absolute errors. The mesh tends to zero and the window contains increasingly many periods. The period average therefore gives precisely $`C_\alpha(c)`$.

## The quarter-loss value

At $`\alpha=1/4`$, $`c=3`$, the unwrapped variance is $`3/4`$. Rescale to a circle of circumference one. Its variance before wrapping is $`1/12`$. For the density $`h(x)=3g_3(3x)`$, integrating over all translates gives Fourier coefficients $`q_*^{k^2}`$, where $`q_*=\exp(-\pi^2/6)`$. Thus

```math
h(x)-h(x-1/2)=4\sum_{k\ge1,\ k\ \mathrm{odd}}
q_*^{k^2}\cos(2\pi kx).
```

This has the sign of $`\cos(2\pi x)`$. For odd $`k`$, $`|\cos(k\theta)|\le k|\cos\theta|`$ by the sine multiple-angle bound after a quarter turn. Since $`q_*\lt1/5`$, the sum of $`kq_*^{k^2}`$ for $`k\ge3`$ is at most $`\sum_{k\ge3}kq_*^k\lt q_*`$. Integrate the positive difference on $`(-1/4,1/4)`$ and subtract it from one to get

```math
\begin{aligned}
C_{1/4}(3)
&=1-\frac4\pi\sum_{\ell\ge0}
\frac{(-1)^\ell q_*^{(2\ell+1)^2}}{2\ell+1}\\
&=0.754232726609381\ldots .
\end{aligned}
```

The first two terms leave error at most $`4q_*^{25}/(5\pi)`$. In contrast, for one logical qubit the deterministic score uses the square-root product. Its affinity is about 0.961688 and its Bell fidelity about 0.980844. Neither number is a probability of exact acceptance.

[Finite checks](../verification/README.md) · [Phase model](model.md) · [Overview](../README.md)
