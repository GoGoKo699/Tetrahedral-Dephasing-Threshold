# Project understanding map

The two path qubits control ordered rotations of a hidden bath. This map develops the tools to ask whether a random classical phase can reproduce the resulting channel and to measure the deviation when it cannot.

The **12 background milestones** connect the physical setup to channel discrimination. The **18 narrative milestones** develop the exact phase body, its attainable threshold and the local witness, then connect them to finite data, the exact universal dephasing weight and the uniqueness of the worst case. Read the [Watrous bridge](WATROUS_BRIDGE.md) alongside the relevant milestones and use the linked scientific pages for exact statements.

| Phase | Milestones | Connection established |
| --- | --- | --- |
| Background | [M01](#m01-path-coherence-and-population)–[M07](#m07-schur-channels) | How an inaccessible bath produces a Schur channel |
| Background | [M08](#m08-a-phase-ensemble)–[M12](#m12-the-complete-test) | How a phase model leads to an operational discrimination test |
| Narrative | [M13](#m13-the-controlled-pauli-gram)–[M21](#m21-from-directional-support-to-membership) | How ordered pulses and symmetry determine the simulable body |
| Narrative | [M22](#m22-the-tetrahedral-threshold)–[M24](#m24-additive-phases-in-the-two-windows) | How to attain the tetrahedral boundary and compare classical phase models |
| Narrative | [M25](#m25-the-separating-normal-and-probe)–[M30](#m30-the-complete-scientific-account) | How to certify the gap, pass to general channels and identify the worst case |

## Phase I · Background and preliminaries

### M01 Path coherence and population

**Central question.** What does dephasing change in a four-path experiment?

**Understanding target.** Recognize diagonal entries as path probabilities and off-diagonal entries as relative coherences. Explain why measuring the path labels alone cannot detect the effect.

**Prerequisites.** None within this map.

**Conceptual connection.** An equal superposition can reveal changes invisible to every computational-basis population readout.

**Canonical sources.** [Channel model](../science/model.md).

### M02 Two path qubits and a bath

**Central question.** Which systems are accessible before and after the pulses?

**Understanding target.** Identify the two accessible path qubits, the inaccessible bath qubit, and the basis labels 00, 01, 10, 11. Distinguish reuse of the bath within a shot from its fresh preparation between independent shots.

**Prerequisites.** [M01](#m01-path-coherence-and-population).

**Conceptual connection.** The two path bits control different pulses, while the bath carries the resulting record across both gates.

**Canonical sources.** [Channel model](../science/model.md).

### M03 Bloch polarization

**Central question.** How do the orientation and length of a Bloch vector enter the physical model?

**Understanding target.** Read $`\rho_v=(I+v\cdot\sigma)/2`$ as a valid bath state for $`\|v\|_2\le 1`$. Distinguish an unpolarized bath, partial polarization, and a pure bath state.

**Prerequisites.** [M02](#m02-two-path-qubits-and-a-bath).

**Conceptual connection.** A radial polarization change weakens all three components, whereas changing the orientation can change classical simulability at a fixed polarization.

**Canonical sources.** [Channel model](../science/model.md).

### M04 Controlled Pauli rotations

**Central question.** Why does the order of the two bath pulses matter?

**Understanding target.** Form the four conditional bath unitaries $`U_{ab}=(iY)^b(iX)^a`$ and derive the fourth from the ordered Pauli product. Track phases attached to the controlled pulse, since phases can differ between coherent histories.

**Prerequisites.** [M02](#m02-two-path-qubits-and-a-bath), [M03](#m03-bloch-polarization).

**Conceptual connection.** Noncommuting bath operations leave different overlaps between pairs of path histories.

**Canonical sources.** [Channel model](../science/model.md).

### M05 Reduction to the path system

**Central question.** How does a coherent controlled interaction give an accessible channel?

**Understanding target.** Evolve a path matrix unit tensored with $`\rho_v`$ under the controlled interaction and take the bath partial trace. Identify the overlap factor multiplying that matrix unit.

**Prerequisites.** [M01](#m01-path-coherence-and-population), [M04](#m04-controlled-pauli-rotations).

**Conceptual connection.** The partial trace converts the inaccessible record into one complex number per pair of paths.

**Canonical sources.** [Channel model](../science/model.md).

### M06 Gram matrices and positivity

**Central question.** What makes the overlap matrix a valid channel input?

**Understanding target.** Factor the correlation matrix as a Gram matrix of bath operators and explain why it is positive semidefinite with unit diagonal. Distinguish its trace of four from the trace of the prepared output state.

**Prerequisites.** [M05](#m05-reduction-to-the-path-system).

**Conceptual connection.** The Gram conditions control admissibility before a classical phase representation is considered.

**Canonical sources.** [Channel model](../science/model.md) · [Watrous bridge](WATROUS_BRIDGE.md).

### M07 Schur channels

**Central question.** How does a correlation matrix define a dephasing channel on every path state?

**Understanding target.** Use $`\mathcal{E}_v(H)=C_v\odot H`$ for entrywise multiplication. Reason with positivity, normalization and the same action on a path register possibly entangled with a reference.

**Prerequisites.** [M05](#m05-reduction-to-the-path-system), [M06](#m06-gram-matrices-and-positivity).

**Conceptual connection.** One matrix determines the complete channel, which is stronger than matching its action on a particular input.

**Canonical sources.** [Channel model](../science/model.md) · [Watrous bridge](WATROUS_BRIDGE.md).

### M08 A phase ensemble

**Central question.** What does the classical simulator draw for each use?

**Understanding target.** Write each realization as a diagonal unitary with one unit-modulus phase per basis path. Allow the four phases to have an arbitrary joint law. Identify the corresponding convex hull of flat rank-one phase matrices.

**Prerequisites.** [M07](#m07-schur-channels).

**Conceptual connection.** The classical question becomes membership in a convex set of correlation matrices.

**Canonical sources.** [Channel model](../science/model.md) · [Phase geometry](../science/phase_geometry.md).

### M09 Compact convex geometry

**Central question.** How can a direction certify that a point lies outside a convex body?

**Understanding target.** Interpret a support function as the largest linear score over the entire body. Explain why one violated bound excludes membership, and why satisfying every directional bound is sufficient.

**Prerequisites.** [M08](#m08-a-phase-ensemble).

**Conceptual connection.** The experiment ultimately estimates the very linear score used in a separating hyperplane.

**Canonical sources.** [Phase geometry](../science/phase_geometry.md) · [Watrous bridge](WATROUS_BRIDGE.md).

### M10 Pauli measurements and binary effects

**Central question.** How does a measured observable become an acceptance probability?

**Understanding target.** For a Hermitian observable with eigenvalues $`\pm1`$, use $`P=(I+W)/2`$ to obtain a binary effect. Match its expectation to the signed average of real measurement outcomes.

**Prerequisites.** [M01](#m01-path-coherence-and-population), [M04](#m04-controlled-pauli-rotations).

**Conceptual connection.** This conversion connects a classical support value to a probability difference with a factor of one half.

**Canonical sources.** [Operational witness](../science/witness.md) · [Watrous bridge](WATROUS_BRIDGE.md).

### M11 Trace norm and discrimination

**Central question.** When does a binary measurement attain the distinguishability of two states?

**Understanding target.** Use the positive spectral projector of the difference of the two density operators. Recover equal-prior success probability $`1/2+\|\rho-\sigma\|_1/4`$ and the corresponding total variation distinction.

**Prerequisites.** [M09](#m09-compact-convex-geometry), [M10](#m10-pauli-measurements-and-binary-effects).

**Conceptual connection.** The state-level factor conventions determine the later comparison between witness probability and unhalved diamond distance.

**Canonical sources.** [Operational witness](../science/witness.md) · [Watrous bridge](WATROUS_BRIDGE.md).

### M12 The complete test

**Central question.** What must the experiment specify before a distance statement is operational?

**Understanding target.** Identify the input, bath preparation, controlled pulses, readout record, comparison class and repetition assumption. Explain what the diamond norm optimizes over, including an optional reference.

**Prerequisites.** [M02](#m02-two-path-qubits-and-a-bath), [M07](#m07-schur-channels), [M08](#m08-a-phase-ensemble), [M11](#m11-trace-norm-and-discrimination).

**Conceptual connection.** The setup now connects the channel membership question to a test that can be run on independent shots.

**Canonical sources.** [Channel model](../science/model.md) · [Operational witness](../science/witness.md) · [Finite data and calibration](../science/finite_data.md) · [Watrous bridge](WATROUS_BRIDGE.md).

## Phase II · Narrative and innovation

### M13 The controlled-Pauli Gram

**Central question.** Where do the three bath components appear in the observed channel?

**Understanding target.** Compute $`C_v=I_4+v_x A+v_y B+v_z D`$, with $`A=Y\otimes I`$, $`B=Z\otimes Y`$ and $`D=X\otimes Y`$. Verify an off-diagonal sign directly from the ordered bath rotations.

**Prerequisites.** [M04](#m04-controlled-pauli-rotations), [M05](#m05-reduction-to-the-path-system), [M07](#m07-schur-channels).

**Conceptual connection.** The multiplier lies in a three-dimensional affine slice of the four-path correlation-matrix set.

**Canonical sources.** [Channel model](../science/model.md).

### M14 The Pauli directions of the slice

**Central question.** What makes $`I_4,A,B,D`$ behave like a logical Pauli algebra?

**Understanding target.** Use pairwise anticommutation and the squares of $`A,B,D`$ to compute the spectrum of $`n_xA+n_yB+n_zD`$. Connect the effect's two eigenspaces to the two signs of a projective measurement.

**Prerequisites.** [M10](#m10-pauli-measurements-and-binary-effects), [M13](#m13-the-controlled-pauli-gram).

**Conceptual connection.** The same algebra controls the positivity of the correlation matrix and the optimal separating effect.

**Canonical sources.** [Channel model](../science/model.md) · [Operational witness](../science/witness.md).

### M15 A twirl that preserves phase simulators

**Central question.** How can the full phase hull be reduced to this slice?

**Understanding target.** Explain how averaging conjugations by $`II,IY,YX,YZ`$ fixes exactly the desired spin algebra. Observe that each conjugation permutes and phases basis coordinates, so averaging preserves the flat-phase convex hull.

**Prerequisites.** [M08](#m08-a-phase-ensemble), [M13](#m13-the-controlled-pauli-gram), [M14](#m14-the-pauli-directions-of-the-slice).

**Conceptual connection.** The twirl is a projection that maps allowed simulators to allowed simulators, making the reduction exact in both directions.

**Canonical sources.** [Phase geometry](../science/phase_geometry.md).

### M16 The body of simulable bath vectors

**Central question.** Which three numbers are retained from one flat phase vector?

**Understanding target.** Use the expectations of $`A,B,D`$ in the normalized flat vector to form $`w(z)`$. Explain why the set $`K=\mathrm{conv}\{w(z)\}`$ is the exact set of bath vectors for phase simulation.

**Prerequisites.** [M09](#m09-compact-convex-geometry), [M15](#m15-a-twirl-that-preserves-phase-simulators).

**Conceptual connection.** The phase experiment supplies a parametrized set of achievable points whose convex hull is the full comparison body.

**Canonical sources.** [Phase geometry](../science/phase_geometry.md).

### M17 Symmetries of support directions

**Central question.** Why can the support calculation start from sorted absolute coordinates?

**Understanding target.** Track the induced transformations of the bath vector under signed permutations of the Pauli axes. Relate the monomial path action and complex conjugation to the resulting invariance of $`K`$.

**Prerequisites.** [M13](#m13-the-controlled-pauli-gram), [M16](#m16-the-body-of-simulable-bath-vectors).

**Conceptual connection.** The symmetry reduces many physically different orientations to one ordered sector while preserving the support value.

**Canonical sources.** [Phase geometry](../science/phase_geometry.md).

### M18 Choosing three relative phases

**Central question.** How can one describe every flat vector without redundant global phase?

**Understanding target.** Fix its first component to one and parameterize the others by two individual phases and one joint phase. Relate the presence of a joint phase to the scope of the simulator.

**Prerequisites.** [M08](#m08-a-phase-ensemble), [M16](#m16-the-body-of-simulable-bath-vectors).

**Conceptual connection.** The joint phase is the classical resource that distinguishes the arbitrary four-path model from additive per-window phases.

**Canonical sources.** [Phase geometry](../science/phase_geometry.md).

### M19 Reducing the torus maximum

**Central question.** How do the three phase variables reduce to a two-variable optimization?

**Understanding target.** Use the three Pauli expectation formulas to maximize over one relative phase and its signs. Identify the square-root term and the product term in the remaining problem.

**Prerequisites.** [M17](#m17-symmetries-of-support-directions), [M18](#m18-choosing-three-relative-phases).

**Conceptual connection.** The square-root term rewards weight on a pair of coordinates, while the product term can make a balanced phase choice preferable.

**Canonical sources.** [Phase geometry](../science/phase_geometry.md).

### M20 The two branches of the support

**Central question.** When does the maximizing phase point move away from the boundary solution?

**Understanding target.** Use the bound on the product of two numbers with a fixed sum of squares. Identify the parameter condition for an endpoint or an interior maximizer, and check feasibility of the equal-magnitude choices.

**Prerequisites.** [M19](#m19-reducing-the-torus-maximum).

**Conceptual connection.** The transition in support is a geometric consequence of a feasible maximizing phase vector rather than a numerical fit.

**Canonical sources.** [Phase geometry](../science/phase_geometry.md).

### M21 From directional support to membership

**Central question.** How can a computed support function decide whether a given bath admits a phase simulator?

**Understanding target.** Intersect the directional half-spaces to recover $`K`$. Understand why the support's Euclidean normalization matters, and why the largest centered ball is determined by the minimum support over unit directions.

**Prerequisites.** [M09](#m09-compact-convex-geometry), [M16](#m16-the-body-of-simulable-bath-vectors), [M20](#m20-the-two-branches-of-the-support).

**Conceptual connection.** The same formula answers both an orientation-specific question and the orientation-independent robustness question.

**Canonical sources.** [Phase geometry](../science/phase_geometry.md).

### M22 The tetrahedral threshold

**Central question.** Why does the balanced direction reach the first loss of classical simulability?

**Understanding target.** Evaluate the support for $`n=(1,1,1)/\sqrt3`$ and connect the symmetry to the exact radial crossing at $`\sqrt3/2`$. Identify the four marker Bloch vectors at full polarization.

**Prerequisites.** [M03](#m03-bloch-polarization), [M17](#m17-symmetries-of-support-directions), [M21](#m21-from-directional-support-to-membership).

**Conceptual connection.** Tetrahedral geometry identifies the most restrictive radius within the controlled-pulse family.

**Canonical sources.** [Phase geometry](../science/phase_geometry.md) · [Channel model](../science/model.md).

### M23 Constructing a boundary simulator

**Central question.** Which phases explicitly realize the channel at the balanced threshold?

**Understanding target.** Apply the four-element monomial twirl to $`z=(1,i,i,i)`$ to obtain a four-phase mixture at the boundary. Mix with complete dephasing to reach lower polarization on the same ray. For the regular tetrahedron use the two overlap moments to find all phases saturating the boundary score. Explain why invertibility fixes the weights.

**Prerequisites.** [M15](#m15-a-twirl-that-preserves-phase-simulators), [M18](#m18-choosing-three-relative-phases), [M22](#m22-the-tetrahedral-threshold).

**Conceptual connection.** This construction makes the threshold attainable and gives explicit classical channel operations.

**Canonical sources.** [Phase geometry](../science/phase_geometry.md) · [Uniqueness of the mixture](../science/boundary.md).

### M24 Additive phases in the two windows

**Central question.** What changes if the phase on a joint path must be the sum of one phase for each window?

**Understanding target.** Specialize the phase parameterization to zero joint phase and interpret the resulting disk $`v_y=0`$. Compare the disk with the larger arbitrary-phase body.

**Prerequisites.** [M16](#m16-the-body-of-simulable-bath-vectors), [M18](#m18-choosing-three-relative-phases), [M21](#m21-from-directional-support-to-membership).

**Conceptual connection.** A witness against additive phase noise can succeed in a regime where a general path-dependent phase simulator still exists.

**Canonical sources.** [Phase geometry](../science/phase_geometry.md) · [Operational witness](../science/witness.md).

### M25 The separating normal and probe

**Central question.** Which one-shot input and measurement direction test departure from $`K`$?

**Understanding target.** Prepare $`|++\rangle`$ to obtain output $`C_v/4`$. Use the normal from a closest point of $`K`$ and derive the phase-class score bound for the resulting binary effect.

**Prerequisites.** [M09](#m09-compact-convex-geometry), [M12](#m12-the-complete-test), [M14](#m14-the-pauli-directions-of-the-slice), [M21](#m21-from-directional-support-to-membership).

**Conceptual connection.** The density-operator signal is the same supporting functional that defines the classical boundary.

**Canonical sources.** [Operational witness](../science/witness.md).

### M26 Reading the witness locally

**Central question.** How can the binary effect be implemented with two local projective measurements?

**Understanding target.** Measure $`Y`$ on the second path qubit. Use its sign to choose the measurement axis on the first qubit and keep the resulting binary decision.

**Prerequisites.** [M10](#m10-pauli-measurements-and-binary-effects), [M14](#m14-the-pauli-directions-of-the-slice), [M25](#m25-the-separating-normal-and-probe).

**Conceptual connection.** The joint observable decomposes by the second path's $`Y`$ eigenvalue. One feed-forward bit selects the proper first-path readout.

**Canonical sources.** [Operational witness](../science/witness.md).

### M27 Matching the diamond upper bound

**Central question.** Why can a reference system or a different input fail to improve the optimal distance?

**Understanding target.** Replace the bath state by the closest classical-simulable bath vector while keeping the same dilation. Use trace-norm contraction to match the witness lower bound for the channel distance.

**Prerequisites.** [M11](#m11-trace-norm-and-discrimination), [M12](#m12-the-complete-test), [M25](#m25-the-separating-normal-and-probe), [M26](#m26-reading-the-witness-locally).

**Conceptual connection.** The upper bound charges the distinguishability of two bath states. The lower bound recovers the whole distance from a simple probe.

**Canonical sources.** [Operational witness](../science/witness.md) · [Watrous bridge](WATROUS_BRIDGE.md).

### M28 Finite data and calibrated errors

**Central question.** How does the ideal witness become a finite-sample test?

**Understanding target.** Separate distance to $`K`$, statistical uncertainty, and pulse-calibration bias. Explain why the claimed accuracy and confidence require charged independent shots and a gap that exceeds the relevant bias.

**Prerequisites.** [M12](#m12-the-complete-test), [M25](#m25-the-separating-normal-and-probe), [M26](#m26-reading-the-witness-locally), [M27](#m27-matching-the-diamond-upper-bound).

**Conceptual connection.** The experiment certifies a witnessed performance gap using actual sample counts and a calibration model.

**Canonical sources.** [Finite data and calibration](../science/finite_data.md) · [Operational witness](../science/witness.md).

### M29 Moving beyond the controlled-Pauli slice

**Central question.** How can one bound the noise required by every four-path Schur channel without knowing its bath?

**Understanding target.** Compare a linear test on the correlation matrices and on phase vectors. Explain how complementary slackness and extremality reduce the problem to a Bloch tetrahedron. Use an inward normal to get three unit coordinates, clip the fourth and see why the inradius bound yields the universal weight $`1-\sqrt3/2`$.

**Prerequisites.** [M07](#m07-schur-channels), [M08](#m08-a-phase-ensemble), [M15](#m15-a-twirl-that-preserves-phase-simulators), [M21](#m21-from-directional-support-to-membership), [M23](#m23-constructing-a-boundary-simulator).

**Conceptual connection.** The three equal face projections leave only one coordinate to change. The four possible changes control every support direction even when the origin is outside the tetrahedron.

**Canonical sources.** [Duality bridge](WATROUS_BRIDGE.md#the-dual-test-for-four-paths) · [Support test](../science/universal.md#from-a-channel-to-a-support-test) · [Clipping](../science/universal.md#clip-one-coordinate) · [Four face distances](../science/universal.md#control-the-four-face-distances).

### M30 The complete scientific account

**Central question.** Why does the balanced experiment attain the unique worst case, and which operations can a simulator perform explicitly?

**Understanding target.** Recover the lower bound from the balanced channel. Explain how equality forces regular rays and why their complementary projectors determine a unique maximizing matrix even among mixtures. Distinguish the sharp four-setting example, the direct general sampler at weight $`1/4`$ and the sharper general existence theorem. Identify which readout and shot guarantees require the controlled-pulse model.

**Prerequisites.** [M23](#m23-constructing-a-boundary-simulator), [M24](#m24-additive-phases-in-the-two-windows), [M27](#m27-matching-the-diamond-upper-bound), [M28](#m28-finite-data-and-calibrated-errors), [M29](#m29-moving-beyond-the-controlled-pauli-slice).

**Conceptual connection.** One hidden qubit suffices to realize the largest possible robustness against complete dephasing. Its local witness supplies an operational test of the boundary. With access to a physical record, use the [four-signal reduction](../science/boundary.md) to explain why the receiver needs two bits even if the two bath holders exchange more messages.

**Canonical sources.** [Channel model](../science/model.md) · [Phase geometry](../science/phase_geometry.md) · [Operational witness](../science/witness.md) · [Finite data and calibration](../science/finite_data.md) · [All equality cases](../science/universal.md#sharpness-and-all-equality-cases) · [Direct sampler](../science/universal.md#a-direct-sampler-at-higher-noise).
