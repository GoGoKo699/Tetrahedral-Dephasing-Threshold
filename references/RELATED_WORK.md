# Related work

## Tetrahedral dephasing and mixed-unitary channels

[Helm and Strunz, *Quantum decoherence of two qubits*, Phys. Rev. A 81, 042314 (2010)](https://doi.org/10.1103/PhysRevA.81.042314) give feasible four-level phase damping outside the random-unitary class. [Buscemi, Chiribella and D’Ariano, *Inverting quantum decoherence by classical feedback from the environment*, Phys. Rev. Lett. 95, 090501 (2005)](https://doi.org/10.1103/PhysRevLett.95.090501) identify the correction obstruction and its contrast with the two- and three-level cases.

[Kayser, Luoma and Strunz, *Geometric characterization of true quantum decoherence*, Phys. Rev. A 92, 052117 (2015)](https://arxiv.org/abs/1508.04027) analyze the tetrahedral Gram geometry and study the same mixture with complete dephasing around their Fig. 3 using a numerical quantumness-of-assistance calculation. Their symmetric example and mixing path are inherited here. The [analytic calculation](../science/phase_geometry.md) fixes the exact transition on that path, characterizes the full controlled-Pauli family, and gives a finite phase mixture at the threshold. The [operational analysis](../science/witness.md) gives the matched channel distance and the local test.

[Harris, Levene, Paulsen, Plosker and Rahaman, *Schur multipliers and mixed unitary maps*](https://arxiv.org/abs/1807.06491) establish the general phase-hull characterization of mixed-unitary Schur multipliers. [Yu, Duan and Xu, *Bounds on the distance between a unital quantum channel and the convex hull of unitary channels*](https://arxiv.org/abs/1201.1172) treat Schur channel distances and mixed-unitary approximation. The distance result in this repository uses the directly observable path-coherence witness against diagonal phase mixtures.

## Other classical comparisons

[Chen et al., *Quantifying the nonclassicality of pure dephasing*, Nat. Commun. 10, 3794 (2019)](https://pubmed.ncbi.nlm.nih.gov/31439832/) use classical Hamiltonian ensembles to classify dephasing dynamics. The present comparison allows arbitrary joint phases for a single terminal channel. The smaller additive-phase model describes phase shifts carried separately by the two pulse windows.

[Sinjorgo, Sotirov and Anjos, *Cuts and semidefinite liftings for the complex cut polytope*](https://arxiv.org/abs/2402.04731) study semidefinite descriptions of the same general convex phase hull. The [four-path extension](../science/universal.md) gives a direct finite-mixture certificate with an elementary bound on the necessary complete-dephasing weight.

[Tetrahedral-Environment-Erasure](https://github.com/GoGoKo699/Tetrahedral-Environment-Erasure/tree/55cf311efdedfee4ee29abc6a848acc8839e3203) uses two accessible bath fragments with conjugate tetrahedral markers. It studies the gap between joint and local bath readout for recovery. Here one hidden bath qubit suffices, and the task is phase simulation and certification of the reduced channel using the path system. The qubit correction alphabet in [Quantum-Temporal-Feedback-Eraser](https://github.com/GoGoKo699/Quantum-Temporal-Feedback-Eraser/blob/7042ad15763aeebaeeeb466e03b775a6537e2d6c/science/exact.md) concerns recovery from bath readout in distinct temporal windows.

## Statistical and educational sources

[Hoeffding, *Probability inequalities for sums of bounded random variables*](https://doi.org/10.1080/01621459.1963.10500830) supplies the concentration bound. [Lindblad, *Completely positive maps and entropy inequalities*](https://doi.org/10.1007/BF01609396) supplies relative-entropy data processing. The [Watrous bridge](../learning/WATROUS_BRIDGE.md) gives the selected educational source and exact reading locators.
