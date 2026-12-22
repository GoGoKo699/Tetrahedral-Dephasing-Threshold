# Related work

## Tetrahedral dephasing and mixed-unitary channels

[Helm and Strunz, *Quantum decoherence of two qubits*, Phys. Rev. A 80, 042108 (2009)](https://doi.org/10.1103/PhysRevA.80.042108) give feasible four-level phase damping outside the random-unitary class. [Buscemi, Chiribella and D’Ariano, *Inverting quantum decoherence by classical feedback from the environment*, Phys. Rev. Lett. 95, 090501 (2005)](https://doi.org/10.1103/PhysRevLett.95.090501) identify the correction obstruction and its contrast with the two- and three-level cases.

[Kayser, Luoma and Strunz, *Geometric characterization of true quantum decoherence*, Phys. Rev. A 92, 052117 (2015)](https://arxiv.org/abs/1508.04027) analyze the tetrahedral Gram geometry and study the same mixture with complete dephasing around their Fig. 3 using a numerical quantumness-of-assistance calculation. Their symmetric example and mixing path are inherited here. The [analytic calculation](../science/phase_geometry.md) fixes the exact transition on that path, characterizes the full controlled-Pauli family, and gives a finite phase mixture at the threshold. The [operational analysis](../science/witness.md) gives the matched channel distance and the local test.

[Harris, Levene, Paulsen, Plosker and Rahaman, *Schur multipliers and mixed unitary maps*](https://arxiv.org/abs/1807.06491) recover the phase-hull characterization of mixed-unitary Schur multipliers of [O’Meara and Pereira, *Self-Dual Maps and Symmetric Bistochastic Matrices*, Theorem 5](https://arxiv.org/abs/1210.2579) as the one-dimensional ancillary case of their tensor-product theorem. [Yu, Duan and Xu, *Bounds on the distance between a unital quantum channel and the convex hull of unitary channels, with applications to the asymptotic quantum Birkhoff conjecture*](https://arxiv.org/abs/1201.1172) treat Schur channel distances and mixed-unitary approximation. The distance result in this repository uses the directly observable path-coherence witness against diagonal phase mixtures.

[Pirinen, *Exact Two-Use Saturation and Strict Three-Use Separation for the Tetrahedral Schur Channel*](https://www.alphaxiv.org/abs/2611.tetrahedral-schur-channel.pdf), December 2026 preprint, Theorem 1, reports the same single-ray threshold and studies distances for parallel uses against mixtures of arbitrary joint unitaries. The question here varies the four-path channel itself at one use.

## The uniform mixing problem

[Li and Tam, *A Note on Extreme Correlation Matrices*](https://doi.org/10.1137/S0895479892240683), Theorem 1, characterize extremality by the span of the row projectors in a Gram factorization. The [rank argument](../science/universal.md#why-a-tetrahedron-appears) gives the short perturbation proof needed here. It reduces the support problem to one or two complex dimensions.

The phase hull also appears in optimization as the complex cut body. [Jarre, Lieder, Liu and Lu](https://doi.org/10.1007/s10898-019-00813-x) derived cuts for the four-dimensional unit modulus lifting. [Sinjorgo, Sotirov and Anjos, *Cuts and semidefinite liftings for the complex cut polytope*](https://arxiv.org/abs/2402.04731), equation (57), Lemma 12 and Appendix A, compute the strength $`2/\sqrt3`$ for one such test with unrestricted phases. Here strength is the maximum score on correlation matrices divided by the maximum phase score. This example already forces the worst-case dephasing weight to be at least $`1-\sqrt3/2`$.

[McBee, *The complex cut body on four labels*](https://hexagonmath.org/pdf/2612.01724v1), December 2026 preprint, Theorems 1–3, reports a semidefinite description, a scalar membership test and a four-atom representation for members. These are relevant to deciding membership and finding short ensembles for a specified matrix.

The [universal proof](../science/universal.md) optimizes the strength over **all** nonzero Hermitian tests with zero diagonal. It bounds the loss from changing one coordinate via the four face distances and identifies every channel requiring the full dephasing weight. The argument uses neither preprint as a proof dependency. The [direct sampler](../science/universal.md#a-direct-sampler-at-higher-noise) uses a different construction with a higher guaranteed noise level.

## Other classical comparisons

[Chen et al., *Quantifying the nonclassicality of pure dephasing*, Nat. Commun. 10, 3794 (2019)](https://pubmed.ncbi.nlm.nih.gov/31439832/) use classical Hamiltonian ensembles to classify dephasing dynamics. The present comparison allows arbitrary joint phases for a single terminal channel. The smaller additive-phase model describes phase shifts carried separately by the two pulse windows.

[Tetrahedral-Environment-Erasure](https://github.com/GoGoKo699/Tetrahedral-Environment-Erasure/tree/55cf311efdedfee4ee29abc6a848acc8839e3203) uses two accessible bath fragments with conjugate tetrahedral markers. It studies the gap between joint and local bath readout for recovery. Here one hidden bath qubit suffices, and the task is phase simulation and certification of the reduced channel using the path system. The [boundary proof](../science/boundary.md) connects the two tasks in a separate realization. It fixes the phase ensemble and hence the four signals to discriminate. The [split-record analysis](https://github.com/GoGoKo699/Tetrahedral-Environment-Erasure/blob/fc71ed5e9744184743b7bf204e441a63a71f7c5f/science/split-records.md) studies how a shared entangled pair helps observers distinguish them.

The qubit correction alphabet in [Quantum-Temporal-Feedback-Eraser](https://github.com/GoGoKo699/Quantum-Temporal-Feedback-Eraser/blob/7042ad15763aeebaeeeb466e03b775a6537e2d6c/science/exact.md) concerns recovery from bath readout in distinct temporal windows.

## Statistical and educational sources

[Hoeffding, *Probability inequalities for sums of bounded random variables*](https://doi.org/10.1080/01621459.1963.10500830) supplies the concentration bound. [Lindblad, *Completely positive maps and entropy inequalities*](https://doi.org/10.1007/BF01609396) supplies relative-entropy data processing. The [Watrous bridge](../learning/WATROUS_BRIDGE.md) gives the selected educational source and exact reading locators.
