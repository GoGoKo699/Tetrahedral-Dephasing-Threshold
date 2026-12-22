# From Watrous to tetrahedral dephasing

Two path qubits control two ordered Pauli rotations of a hidden bath qubit. A coherent input records the pairwise overlaps of the four bath histories. The experiment asks whether classical probability over four path-dependent phases can reproduce all of those overlaps at once.

The educational anchor is **John Watrous, *The Theory of Quantum Information***, Cambridge University Press, 2018. The links below point to the author-hosted manuscript in its standard layout. The [author’s page](https://jhwatrous.github.io/books-and-courses.html#the-theory-of-quantum-information) links the complete text, individual chapters and errata. [Publisher record](https://doi.org/10.1017/9781316848142).

The [30-milestone map](MILESTONES.md) develops the full argument. The bridge below connects selected textbook results to the experiment and includes one complete example on the balanced bath axis.

## Targeted readings

| Project use | Watrous manuscript | What to bring to the project |
| --- | --- | --- |
| Preparing a bath and tracing it out, M02–M07 | [§§2.1.2–2.1.3](https://jhwatrous.github.io/TQI.2.pdf), [§§2.2.1–2.2.2](https://jhwatrous.github.io/TQI.2.pdf#page=15) | Density operators, partial trace, and the representation of channels through an interaction with an environment. |
| Identifying classical phase mixtures, M07–M09 and M15–M16 | [§4.1.1, Definition 4.2](https://jhwatrous.github.io/TQI.4.pdf#page=2), [§4.1.3, Propositions 4.17–4.18 and Theorem 4.19](https://jhwatrous.github.io/TQI.4.pdf#page=19) | A mixed-unitary channel is a convex mixture of unitary conjugations. For a Schur channel, every Kraus representation uses diagonal operators. A positive semidefinite Schur matrix with unit diagonal defines a channel. |
| Building the binary witness, M10–M11 and M25–M26 | [§2.3.1](https://jhwatrous.github.io/TQI.2.pdf#page=43), [§3.1.1, Theorems 3.4 and 3.7](https://jhwatrous.github.io/TQI.3.pdf#page=5) | The Holevo–Helstrom theorem converts a spectral projector into a binary discrimination test. The convex-set form connects separating measurements and nearest alternatives. |
| Matching the channel-distance bound, M12 and M27 | [§3.3.2](https://jhwatrous.github.io/TQI.3.pdf#page=43), [§3.3.3, Theorem 3.52](https://jhwatrous.github.io/TQI.3.pdf#page=54) | The completely bounded trace norm includes an untouched reference. Compare a lower bound from one explicit input with an upper bound valid for every input and reference. |
| Bounding every four-path test, M09 and M29–M30 | [§1.2.3, Theorem 1.18 and Proposition 1.19](https://jhwatrous.github.io/TQI.1.pdf#page=53) | Slater’s theorem turns a strict feasibility check into a matching dual optimum. Complementary slackness places optimal Gram vectors in the kernel of a positive matrix. |
| Interpreting repeated data, M28 | [§§5.1.1–5.1.2](https://jhwatrous.github.io/TQI.5.pdf), [§5.2.3, Theorem 5.35](https://jhwatrous.github.io/TQI.5.pdf#page=31) | Relative entropy controls distinguishability under classical and quantum processing. In the project it bounds what the retained measurement records can reveal from fresh bath preparations. |

## Translate the notation

| Textbook object | In this project |
| --- | --- |
| Product space $`{\mathcal{X}}\otimes{\mathcal{Y}}`$ | The accessible two-qubit path system and the bath are separate registers. A reference in a discrimination problem is a further register held by the observer. |
| Schur product and its matrix in §4.1.3 | $`\mathcal{E}_v(H)=C_v\odot H`$, with $`\odot`$ denoting multiplication entry by entry in the path basis. |
| Conjugation by a diagonal unitary | A phase vector $`z=(z_j)_j`$ with $`\lvert z_j\rvert=1`$ gives the Schur matrix $`zz^\dagger`$. |
| Binary effect $`\mu(1)`$ | $`P_n=(I_4+n_x A+n_y B+n_z D)/2`$, where $`A=Y\otimes I`$, $`B=Z\otimes Y`$, $`D=X\otimes Y`$. |
| Completely bounded trace norm | The unhalved diamond norm used throughout this project. |

For two specified channels with equal prior probabilities, the best success probability is $`1/2+\|\mathcal{E}-\mathcal{F}\|_\diamond/4`$.

## From overlaps to a convex body

Take a path ket $`|j\rangle`$ to $`|j\rangle`$ with the bath unitary $`U_j`$ applied. On the path matrix unit $`|j\rangle\langle k|`$, the partial trace gives the coefficient $`C_v[j,k]=\mathrm{Tr}(U_j\rho_v U_k^\dagger)`$. On $`|++\rangle`$, every entry of the input density matrix is $`1/4`$, so the output is $`C_v/4`$. The division by four normalizes the state. The multiplier itself has unit diagonal. [Controlled-Pauli model](../science/model.md).

Watrous’s Schur-channel characterization reduces mixed-unitary membership of this channel to averages of flat phase matrices. The project then uses the particular affine slice $`C_v=I_4+v_xA+v_yB+v_zD`$. Its Pauli twirl fixes that slice while preserving the phase ensemble. This gives a three-dimensional body $`K`$ of simulable bath vectors. Computing its support function is the project’s extra step. An additive phase model for separate pulse windows restricts the available flat vectors further. [Phase geometry](../science/phase_geometry.md).

## One full test on the balanced axis

Let $`n=(1,1,1)/\sqrt3`$ and $`v=rn`$. The positive projector of $`n_x A+n_y B+n_z D`$ is $`P_n`$, because these Pauli operators anticommute and the square of their normalized linear combination is the identity. The experiment accepts with probability $`(1+r)/2`$. The classical support in this direction is $`\sqrt3/2`$, so every phase mixture accepts with probability at most $`(2+\sqrt3)/4`$. At equality the four Pauli images of $`z=(1,i,i,i)`$ give a simulator with four equiprobable phase settings. Mixing with complete dephasing reaches all smaller radii on this ray. [Tetrahedral threshold and simulator](../science/phase_geometry.md).

At $`r=1`$, the test accepts every ideal shot, while the best phase simulator accepts with probability $`(2+\sqrt3)/4`$. To implement $`P_n`$, measure $`Y`$ on the second path qubit and call its sign $`s`$. Measure the first qubit along the observable $`n_xY+s n_yZ+s n_zX`$ and accept its positive result. The two local measurements reproduce the spectral projector because conditioning on $`s`$ replaces the second-qubit $`Y`$ by that eigenvalue. [Local witness](../science/witness.md).

For this ray, the measured probability gap above the boundary is $`(r-\sqrt3/2)/2`$. Twice that gap is a lower bound on the unhalved diamond norm. The upper bound uses the very same controlled interaction with the boundary bath state substituted. The trace norm between the two bath states is $`r-\sqrt3/2`$, and applying a joint quantum channel followed by a partial trace cannot increase that difference. The argument holds even if the path input has an untouched reference. Thus the product-state experiment achieves the full distance to the phase class for this ray, and the nearest-point argument in the science gives the corresponding result for general orientations. [Distance proof](../science/witness.md).

[Finite data](../science/finite_data.md) require calibration and sampling allowances before claiming a positive separation.

## The dual test for four paths

The balanced example still leaves a question. Could a less symmetric bath require more complete dephasing? A support test assigns the score $`\mathrm{Tr}(HX)`$ to a four-path correlation matrix $`X`$. Take $`H`$ Hermitian with zero diagonal so that mixing with complete dephasing simply multiplies the score by the visibility.

In [Watrous §1.2.3](https://jhwatrous.github.io/TQI.1.pdf#page=53), take the constraint map to keep just the diagonal, with prescribed output $`I_4`$, and the objective matrix to be $`H`$. The constraint map is its own adjoint, so only the diagonal $`y`$ of a dual variable matters. The dual slack $`S=\mathrm{Diag}(y)-H`$ must be positive semidefinite. For each feasible $`X`$,

```math
\sum_i y_i-\mathrm{Tr}(HX)=\mathrm{Tr}(SX)\ge0.
```

At an optimum the difference vanishes by strong duality. Therefore $`S`$ annihilates the range of $`X`$. On a phase matrix $`zz^\dagger`$, the same difference is $`z^\dagger S z`$. This is the reason to look for a kernel vector that is almost flat.

For the balanced pure bath, write $`C_*=I_4+(A+B+D)/\sqrt3`$. Choose $`H=(C_*-I_4)/4`$ and $`y_i=1/4`$. The matrix $`C_*/2`$ is a projection. Thus $`S=(I_4-C_*/2)/2`$ is positive, $`SC_*=0`$ and the optimum score is one. The slack has diagonal entries $`1/4`$. The inward direction of one regular face gives a kernel vector with moduli $`(\sqrt3,1,1,1)`$ after relabeling. Changing only the first modulus to one costs

```math
\frac14(\sqrt3-1)^2=1-\frac{\sqrt3}{2}.
```

The [universal proof](../science/universal.md) compares all four choices for an arbitrary extreme frame, then proves that equality forces the balanced geometry. Clipping controls one score at a time. A simulator needs to reproduce all entries together. The [direct construction](../science/universal.md#a-direct-sampler-at-higher-noise) uses outward normals and random phases for that task at a guaranteed weight of $`1/4`$.

## From the four settings to a measurement

Use [Watrous §§2.2.2 and 2.3.1](https://jhwatrous.github.io/TQI.2.pdf) to pass from a measurement effect to a channel branch. Work through [the boundary factorization](../science/boundary.md) with marker columns $`M=WZ/2`$. A bra $`w_k^\dagger`$ on the bath returns row $`k`$ of $`Z/2`$. Each entry has modulus one half, so the outcome probability is one quarter for every input. The receiver multiplies by the conjugate phases.

Now try combining two different rows into one classical outcome. Exact correction would make the corrected Choi operator a multiple of the rank-one Choi operator of the identity. Every corrected Kraus operator would therefore be scalar. Since both rows give invertible diagonal operators, the same nonzero correction Kraus operator could undo both only if the rows were proportional. Invertibility of $`Z`$ rules this out. This explains why keeping the label matters. The project’s equality proof rules out replacing all four rows by a different ensemble.
