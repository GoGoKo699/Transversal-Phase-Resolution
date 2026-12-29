# Sampling bounds and a code with many charge sectors

## Converse by averaging locations

Average E uniformly only to upper bound the worst-pattern score. Measure the erased charge T and forget E. Measurement increases root fidelity and joint concavity permits this averaging. The resulting label distributions have affinity at least the average erased-state root fidelity. Conditional on total weight w, T has the hypergeometric law of k draws from n objects with w marked. Indeed all projectors used here are diagonal and every weight-w string has that sampling law after averaging.

Use Y=nT/k. Conditional on w its mean is w and

    Var(Y)/n = (n−k)n/[k(n−1)] · p(1−p),     p=w/n.

For m≫√n the nearest allowed residue confuses the labels with probability O(n/m²) by Chebyshev. The affinity of these binary decisions vanishes. Conversely encode the vacuum and the uniform superposition of strings at weight m/2. A decoder measuring whether any excitation remains misses label one with probability at most (k/n)^(m/2) for every pattern. This yields the limit 1/2.

When m/√n → c in (0,∞), add to Y/√n independent centered normal noise of variance

    [(1−α)/α] · [1/4 − q(1−q)],     q=T/k.

This is a stochastic postprocessing using only T. For any sequence of weights with p converging to an interior point, the centered sampling estimator divided by √n converges to a normal with variance [(1−α)/α] p(1−p) evaluated at that limit. This follows by the Stirling expansion below on bounded standardized intervals and the variance bound on the tails. At limits zero or one the sampling error vanishes in probability. Since q−p tends to zero in probability, the combined centered error always tends to the same normal of variance σ². Compactness gives uniform convergence against bounded continuous tests by subsequence contradiction.

Subtract b/√n, divide by m/√n and reduce modulo one. For the two labels the limits are a wrapped normal and its half-turn shift. Every finite interval partition increases affinity. Partition probabilities converge, and refining the partition gives A(c) by continuity of the densities. The result is an upper bound even for codes with irregular charge distributions.

## One encoder for every pattern

Assume m=O(√n). Use weights with distance at most H=⌊n^(2/3)⌋ from n/2. For label i take all such weights w in its residue, with b=0. Superpose independent Haar unit vectors in their weight spaces with equal amplitude across weights for that label. Every draw implements the gate exactly. The expected erased diagonal state for each label is uniform conditional on T, with T distributed as the equally weighted mixture of the corresponding hypergeometrics. The expected off-diagonal block vanishes.

Here is a uniform concentration argument. Let D be the smallest sector dimension in the interval. Stirling gives D=2^(n−o(n)). For sectors w,v with projectors P_w,P_v and independent vectors x,y, the mean squared Hilbert–Schmidt norm of Tr_S |x⟩⟨y| is

    Tr[(Tr_E P_w)(Tr_E P_v)] / (rank P_w · rank P_v) ≤ 2^k / D.

Expand in product bases to get the identity and use Tr_E P_w ≤ 2^k I. For x=y subtract the mean. The Haar second moment (I+swap) on the sector tensor square divided by D_w(D_w+1), with D_w=rank P_w, yields the same upper bound after the squared mean cancels the direct term. Conversion to trace norm costs 2^(k/2). Summing the polynomially many terms gives mean deviation at most poly(n) 2^k/√D, exponentially small since α < 1/2.

For simultaneity, the trace-norm deviation of each block changes by at most twice the Euclidean displacement of any one unit vector. This follows from the trace norm of a rank-one operator and contraction under partial trace. Reveal the independent sphere variables one at a time. Conditional expectation over future variables preserves that Lipschitz constant. Lévy concentration on a sphere of real dimension 2D_w−1 bounds each conditional martingale increment exceeding n⁻⁴ by C exp(−c₀ D n⁻⁸), for absolute positive constants. At most 2(n+1) increments per block suffice. Union over four blocks and at most 2^n erased sets still leaves positive probability of uniform o(1) error. Fix such a draw. The decoder argument in the [model](model.md) reduces achievability to the two mixture laws.

## Evaluating the mixtures

Let α_n=k/n. For y=t/α_n, z=(y−w)/√n and p=w/n, the conditional probability is

    P_w(t) = binom(w,t) binom(n−w,k−t) / binom(n,k).

On bounded z and p in a compact interior interval, Stirling gives

    P_w(t) = [φ_v(z)+o(1)]/(α_n√n),
    v = (1−α_n)p(1−p)/α_n,

where φ_v denotes normal density of variance v. To see uniformity expand the binary entropy in the two numerator terms around α_n. Opposite deviations cancel linearly. The second derivative −1/[α_n(1−α_n)] gives −z²/(2v) in the log ratio. The third-order remainders are O(1/√n) on each bounded interval and the square-root prefactors give the displayed normalization.

In the central code window v tends uniformly to σ². Replace each sampling law by these discrete Gaussian weights on the full integer lattice. Their total absolute error tends uniformly to zero by first restricting to bounded z, then sending the bound to infinity using Chebyshev and Gaussian tails. This replacement remains valid after mixing.

Write c_n=m/√n. Each residue has 2H/m+O(1) terms. For y in the central interval, the resulting mixture for label i can therefore be replaced in total absolute error o(1) by

    [c_n/(2H α_n)] g_{c_n}((y−i m/2)/√n),

and by zero outside. Indeed centers within R√n of either edge carry O((R√n+m)/H) relative mass. For all other centers, crossing an edge costs a Gaussian tail. For extra centers added outside the window, group them in strips of width √n at each edge. Each strip contributes at most O((√n+m)/H) times the corresponding Gaussian tail, summable over strips. These estimates also cover c_n tending to zero.

For c_n → c positive, the sampled densities are uniformly smooth in the rescaled coordinate. The lattice mesh 1/(α_n√n) vanishes and the interval contains a diverging number of periods. Averaging the square-root product gives A(c). For c_n → 0 the shifted Riemann sums c_n g_{c_n} converge uniformly to one, since the error is bounded by c_n times the integral of the absolute derivative of φ. The affinity tends to one. All replacements preserve the limit by the square-root distance bound from total variation. This finishes both the construction and the transition law.

[Model](model.md) · [Finite check](../verification/check.py) · [Learning guide](../learning/README.md) · [References](../references/RELATED_WORK.md)
