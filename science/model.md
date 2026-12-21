# Model and results

A system with four interfering paths interacts twice with the same hidden qubit. A fresh bath state is supplied before each run. We ask whether its effect on the paths can be simulated by drawing classical phases, and how far outside that class the resulting channel can be.

## Two controlled rotations

The path register consists of two qubits, with basis labels $`(a,b)\in\{0,1\}^2`$ in the order $`00,01,10,11`$. The first qubit controls a bath rotation $`iX`$, and the second controls $`iY`$. The path registers themselves are left in the coherent control basis. In branch $`(a,b)`$ the bath receives

```math
U_{ab}=(iY)^b(iX)^a.
```

These gates give the four bath unitaries $`I,iY,iX,iZ`$ in path order. The bath starts in $`\rho_v=(I+v_xX+v_yY+v_zZ)/2`$ for $`\|v\|_2\le1`$. We trace it out and write the path channel as $`\mathcal{E}_v(M)=C_v\circ M`$, with $`\circ`$ the entrywise product. In fact,

```math
\begin{aligned}
(C_v)_{jk}&=\mathrm{Tr}(U_j\rho_v U_k^\dagger),\\
C_v&=I+v_x A+v_y B+v_z D,\\
(A,B,D)&=(Y\otimes I,Z\otimes Y,X\otimes Y).
\end{aligned}
```

The first identity follows by applying the joint unitary to $`|j\rangle\langle k|\otimes\rho_v`$. The second follows from Pauli multiplication. For example $`(C_v)_{00,01}=-iv_y`$, $`(C_v)_{00,10}=-iv_x`$, and $`(C_v)_{00,11}=-iv_z`$. The three system matrices satisfy $`AB=iD`$ and its cyclic versions, and each squares to the identity. Thus the eigenvalues of $`C_v`$ are $`1+\|v\|_2`$ and $`1-\|v\|_2`$, each twice. The output on $`|+\rangle|+\rangle`$ is $`C_v/4`$.

## Classical phase models

The principal comparison class $`\mathcal{R}`$ draws an arbitrary joint classical phase vector $`z=(z_{00},z_{01},z_{10},z_{11})`$ with $`|z_j|=1`$, and applies the phase unitary $`\mathrm{diag}(z)`$. The distribution is independent of the path input and can correlate all four phases. Its Schur matrices are precisely convex mixtures of $`zz^\dagger`$. A Schur channel with any mixed-unitary representation has a representation of this form. Indeed, a unitary in the mixture must fix every basis ray, since the mixture sends each basis projector to itself and these outputs are pure.

A narrower comparator adds one random phase in each window. Its phase vectors factor as $`(1,e^{i\alpha},e^{i\beta},e^{i(\alpha+\beta)})`$ up to a common phase. The random variables may be correlated. Membership for this comparator and for the arbitrary joint model are different physical questions. We use unhalved diamond norm throughout.

## Main results

**Exact classification.** The bath polarizations simulable by arbitrary joint phases form a convex body $`K`$ inside the unit Bloch ball. Its [support function](phase_geometry.md) is explicit for every direction, and the largest origin-centered ball it contains has radius $`\sqrt3/2`$. At the equally polarized direction $`(1,1,1)/\sqrt3`$ the classical threshold is attained by a uniform mixture of four phase vectors. Along a single coordinate axis a pure bath is classically simulable. For separate additive phases, the body is exactly the unit disk $`v_y=0`$.

**Operational distance.** The [closest-classical distance](witness.md) in unhalved diamond norm is the Euclidean distance from $`v`$ to $`K`$. One product input and two local system readouts, with one feed-forward bit, attain its witness for a fixed outside direction. The probe has no bath access. When the polarization is unknown, the [finite-data protocol](finite_data.md) uses three product-measurement settings and attains the minimax order in gap and confidence for the stated fresh-bath model.

**All four-path channels.** Mixing any four-path Schur channel with complete dephasing at weight $`1-\sqrt3/2`$ guarantees an exact joint phase model. Only regular tetrahedral Gram matrices require this much, up to path permutation and rephasing. The [universal proof](universal.md) covers asymmetric frames and higher ranks. The [direct sampler](universal.md#a-direct-sampler-at-higher-noise) attains a universal weight of $`1/4`$ from a frame decomposition. On the balanced ray, the four-setting sampler attains the sharp weight itself.

The controlled rotations need a calibrated bath axis or an error budget. This model concerns the reduced channel at a fixed readout time. It neither infers an environment Hamiltonian from one test nor assumes that a classical simulator for the terminal channel reproduces intermediate interventions.
