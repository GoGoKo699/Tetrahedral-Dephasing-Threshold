# What the tetrahedral boundary forces the bath to measure

At the [sharp dephasing threshold](universal.md), the regular tetrahedron has **a unique classical phase mixture**. Every phase simulator draws the same four diagonal unitaries with probability $`1/4`$ each, up to global phases and repetitions. This fixes the information a bath measurement must deliver for exact recovery. The receiver needs exactly four possible messages, or two bits, whenever recovery is feasible.

## Four phase settings

Let $`T`$ have the four tetrahedral qubit markers $`t_j`$ as columns. Write $`C=T^\dagger T`$, $`s=\sqrt3`$ and $`Z_{ij}=C_{ij}/|C_{ij}|`$. The tetrahedral rays give $`TT^\dagger=2I`$ and $`|C_{ij}|=1/s`$ off the diagonal. Thus $`C^2=2C`$ and $`Z=I+s(C-I)`$.

Let $`G`$ be the **marker Gram matrix** at the threshold. The system Schur matrix is $`G^T`$ because tracing out the markers multiplies $`|i\rangle\langle j|`$ by their overlap in reverse order. Direct multiplication gives

```math
G=(1-s/2)I+(s/2)C=Z^\dagger Z/4,
\qquad (Z/2)^{-1}=Z-2I.
```

So the simulator can choose a row $`k`$ of $`Z`$ uniformly and apply $`D_k=\mathrm{diag}(Z_{kj})`$. These settings also arise from the [one-coordinate clipping argument](universal.md#clip-one-coordinate). In column $`k`$ of $`sC`$, only the diagonal entry has modulus above one. Clipping it to one gives column $`k`$ of $`Z`$, the conjugate of the corresponding row.

## Why no other phases work

Any phase simulator gives $`G=\mathbb E[zz^\dagger]`$ for a random vector of unit-modulus entries, with system phases $`\bar z_j`$. We bound the score $`z^\dagger C z=\|Tz\|^2`$ and identify every maximizer.

For a unit qubit vector $`u`$, put $`x_j=|\langle t_j|u\rangle|^2`$. If $`n_j`$ and $`m`$ are their respective Bloch vectors, then $`x_j=(1+n_j\cdot m)/2`$. Using $`\sum_j n_j=0`$ and $`\sum_j n_j n_j^T=4I/3`$ gives

```math
\sum_j x_j=2,\qquad \sum_j x_j^2=4/3.
```

These moments fix the sum of any quadratic in $`x_j`$. Choose $`a=1/s`$ and the quadratic $`q`$ given by

```math
q(y^2)=y+\frac{(1-y)(y-a)^2(y+1+2a)}{2a(1+a)^2}.
```

The odd powers cancel. For $`0\le y\le1`$ the added term is nonnegative and vanishes only at $`a`$ and $`1`$. At $`u=t_0`$ the overlaps have exactly those moduli, so the fixed sum of $`q(x_j)`$ equals $`1+s`$. The dual formula for the norm and the triangle inequality give

```math
\|Tz\|\le\max_{\|u\|=1}\sum_j|\langle u|t_j\rangle|
\le 1+s.
```

Equality in the second bound requires every $`x_j`$ to be $`1/3`$ or $`1`$. Their sum forces exactly one $`1`$, so $`u`$ lies on a marker ray $`t_k`$. Equality in the first bound aligns all $`\langle t_k|t_j\rangle z_j`$ in phase. This makes $`z`$ column $`k`$ of $`Z`$ up to a common phase.

Finally $`\mathbb E\|Tz\|^2=\mathrm{Tr}(CG)=(1+s)^2`$. The nonnegative gap has zero expectation, so even a continuous mixture uses only those four rays almost surely. If their probabilities are $`p_k`$, then $`G=Z\,\mathrm{diag}(p)Z^\dagger`$. Since $`Z`$ is Hermitian and invertible, $`p_k=1/4`$ for all $`k`$.

## From a physical record to four orthogonal signals

Consider the isometry $`|j\rangle\mapsto|j\rangle|t_j\rangle_A|b_j\rangle_B`$ where the unit vectors $`b_j`$ have pairwise overlap $`s/2`$. Its marker matrix $`M=[t_j\otimes b_j]`$ satisfies $`M^\dagger M=G`$. Set

```math
W=M(Z-2I),\qquad W^\dagger W=I,\qquad M=WZ/2.
```

**Exact recovery is equivalent to perfect discrimination of the four columns $`w_k`$ of $`W`$.** Both tasks allow the same bath operations and any fixed shared pure resource $`\chi`$. In the discrimination task the signals are $`w_k\otimes\chi`$. The system receiver gets only a classical message and must restore every input with any reference on every outcome.

For sufficiency, a measurement distinguishing the signals acts on their span as the four basis projectors after grouping by label. Indeed each correct effect has expectation one on its signal and zero on the others, and lies between zero and identity. From $`M=WZ/2`$ the system operation for label $`k`$ has a single Kraus operator $`D_k/2`$. Any finer outcome has a proportional operator because its effect on the span is bounded by that same rank-one projector. Applying $`D_k^\dagger`$ restores the joint state with any reference, with probability $`1/4`$.

For necessity, decompose each bath effect into rank-one terms, keeping its receiver message fixed. For continuous outcomes, use effect densities with respect to the trace measure, with the following statements understood almost everywhere. Each bra gives a diagonal system Kraus operator $`D`$ by evaluation on the columns of $`M`$ with $`\chi`$ appended. Let $`L_r`$ be the Kraus operators of the trace-preserving correction for that message. The corrected channel is the identity, whose Choi matrix has rank one. Thus every $`L_rD`$ is scalar times identity, and summing $`D^\dagger L_r^\dagger L_rD`$ gives $`D^\dagger D=pI`$. For $`p>0`$, some $`L_rD`$ is nonzero. That $`L_r`$ is invertible, forcing every nonzero $`D`$ under this same message to be proportional.

Consequently the uncorrected channel gives a phase mixture. Uniqueness forces each nonzero message to select just one row of $`Z`$. By invertibility, a bra producing that row on $`M`$ vanishes on all other columns of $`W`$, with the same resource appended. Grouping the **original** messages by row therefore distinguishes the four signals. Effects of zero probability on the markers vanish on their entire span and can be grouped arbitrarily. No physical refinement or extra communication is needed. All four labels occur, so fewer than four messages cannot suffice.

Only the four-dimensional signal subspace is constrained. How the bath holders realize this measurement inside the larger product space determines the cost of separated access. [Tetrahedral Environment Erasure](https://github.com/GoGoKo699/Tetrahedral-Environment-Erasure/blob/9d0ecf08beb4b6d8d5594155d53ed6dc32e4e237/science/split-records.md) develops the one-way obstructions, interactive protocols and bounds on shared entanglement. Messages between the holders are counted separately from the two bits sent to the receiver.
