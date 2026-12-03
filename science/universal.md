# Mixing an arbitrary four-path dephasing channel

Consider a Schur channel on four paths with correlation matrix $`C`$, so $`C\succeq 0`$ and $`C_{ii}=1`$. Complete dephasing has correlation matrix $`I_4`$. Define $`\lambda_4`$ as the least weight of complete dephasing that makes every four-path Schur channel a mixture of diagonal phase unitaries. The bounds are

```math
1-\frac{\sqrt{3}}{2}\ \le\ \lambda_4\ \le\ \frac14.
```

The [tetrahedral channel](phase_geometry.md) attains the lower endpoint for its particular ray. The upper bound applies to arbitrary four-path correlations, including channels outside the controlled-pulse model. The exact universal value within this interval remains open here.

## Sharp value for tight qubit frames

The tetrahedral threshold is worst-case over the entire rank-two tight-frame class $`C^2=2C`$. In that class the Gram spinors satisfy $`\sum_i|u_i\rangle\langle u_i|=2I_2`$. Thus their unit Bloch vectors sum to zero. Put $`a=(x_1+x_2)/2`$, $`b=(x_1+x_3)/2`$ and $`c=(x_1+x_4)/2`$. The four vectors are then

```math
a+b+c,\qquad a-b-c,\qquad -a+b-c,\qquad -a-b+c.
```

Subtracting their unit-norm equations shows that $`a,b,c`$ are pairwise orthogonal. In a right-handed qubit frame these four points are the images of one Bloch vector under the identity and the three Pauli conjugations. Zero components are allowed by completing the orthogonal axes. The controlled-pulse convention takes the transpose of the marker Gram matrix. Transposition, diagonal phase conjugation and permutation all preserve the set of phase mixtures and fix $`I_4`$. Therefore the [exact pulse-family body](phase_geometry.md) applies to all these tight correlations. Its largest centered ball has radius $`\sqrt3/2`$, and the tetrahedral ray attains this boundary. Any four-path correlation that requires more mixing must lie outside the tight-frame class.

## Construct a simulator from a qubit frame

It suffices to handle extreme correlation matrices. Every such matrix has rank at most two. Indeed, write $`C=UU^\dagger`$ with $`r`$ linearly independent columns. A nonzero Hermitian $`r\times r`$ matrix $`B`$ with $`\mathrm{diag}(UBU^\dagger)=0`$ exists when $`r^2>4`$. For sufficiently small $`\epsilon>0`$, the distinct correlation matrices $`U(I\pm\epsilon B)U^\dagger`$ then average to $`C`$. A rank-one extreme already gives a single phase vector.

For a rank-two matrix, take unit vectors $`u_i\in\mathbb C^2`$ with $`C_{ij}=\langle u_i|u_j\rangle`$. Let $`x_i\in\mathbb R^3`$ be the unit Bloch vector of $`u_i`$ and let $`T=\mathrm{conv}\{x_i\}`$. Write $`h_T(n)=\max_i x_i\cdot n`$. If $`T`$ is a tetrahedron of positive volume, choose each outward unit face normal $`n_f`$ with weight $`p_f`$ equal to its face area divided by the total surface area. Then

```math
\sum_f p_f n_f=0,\qquad
\sum_f p_f h_T(n_f)=r,
```

where $`r`$ is the inradius of $`T`$. The first identity is the flux of a constant vector field through the closed surface. For the second, let $`c`$ be the incenter. Each supporting plane obeys $`h_T(n_f)=c\cdot n_f+r`$. For a degenerate $`T`$, take the two opposite unit normals of a containing plane with weight $`1/2`$ each. The same identities then hold with $`r=0`$.

For each face direction, choose a unit spinor $`\psi_f`$ with Bloch vector $`n_f`$, and set $`t_f=1+h_T(n_f)`$. The simulator draws $`f`$ with probability $`p_f t_f/(1+r)`$, omitting zero terms. Conditional on $`f`$, draw four independent unit phases $`z_i`$ with means

```math
m_i(f)=\frac{\sqrt{2}\langle u_i|\psi_f\rangle}{\sqrt{t_f}}.
```

These means have modulus at most one because $`2|\langle u_i|\psi_f\rangle|^2=1+x_i\cdot n_f\le t_f`$. For instance, use the phase of the desired mean and its negative with probabilities $`(1\pm |m_i(f)|)/2`$. Apply the diagonal unitary with entries $`z_i`$. Since $`\sum_f p_f|\psi_f\rangle\langle\psi_f|=I_2/2`$, its phase correlations obey

```math
\mathbb E[z_i\overline z_j]
=\frac{1}{1+r}\sum_f 2p_f\langle u_i|\psi_f\rangle\langle\psi_f|u_j\rangle
=\frac{C_{ij}}{1+r}\qquad (i\ne j).
```

When $`t_f=0`$, the corresponding overlaps are all zero, so the formula includes the omitted term correctly. The diagonal correlations are one on every draw. The simulator therefore produces $`I_4+(C-I_4)/(1+r)`$ exactly.

For a tetrahedron with vertices on the unit sphere, $`r\le1/3`$. To see this, use the positive barycentric weights $`a_i=r/H_i`$ of the incenter, where $`H_i`$ is the altitude from $`x_i`$ to its opposite face. The component of $`x_i-c`$ perpendicular to that face has magnitude $`H_i-r`$. Consequently,

```math
1-\|c\|_2^2
=\sum_i a_i\|x_i-c\|_2^2
\ \ge\ r^2\sum_i a_i(a_i^{-1}-1)^2
=r^2\left(\sum_i a_i^{-1}-7\right)
\ \ge\ 9r^2 .
```

The last inequality uses $`\sum_i a_i=1`$. Every rank-two extreme therefore admits visibility $`1/(1+r)\ge3/4`$. Add complete dephasing to reduce each visibility to the common value $`3/4`$, then mix over a convex decomposition of $`C`$ into extreme matrices. All draws count and there is no postselection.

## Exact optimization for the remaining gap

Use $`\mathcal{E}_4=\{C\succeq0:\mathrm{diag} C=\mathbf1\}`$ and $`\mathcal{F}_4=\mathrm{conv}\{zz^\dagger:|z_i|=1\}`$. The universal threshold is the least dilation toward $`I_4`$ carrying $`\mathcal{E}_4`$ into $`\mathcal{F}_4`$. Its dual form is

```math
\lambda_4
=\sup_{\substack{S\succeq0,\ \mathrm{Tr}S=1\\
                  SC=0\ \text{for some } C\in\mathcal{E}_4}}
  \ \min_{|z_i|=1} z^\dagger S z .
```

To derive it, compare the two support functions for each nonzero Hermitian test $`H`$ with zero diagonal. The support of $`\mathcal{E}_4`$ has the primal objective $`\max_{C\in\mathcal{E}_4}\mathrm{Tr}(HC)`$ and the dual objective $`\min_y\sum_i y_i`$ subject to $`S=\mathrm{Diag}(y)-H\succeq0`$. Strict primal feasibility gives equality, and any optimal primal and dual pair obeys $`SC=0`$. The support of $`\mathcal{F}_4`$ is $`\mathrm{Tr}S-\min_z z^\dagger S z`$, so the required weight on the completely dephasing term is $`\min_z z^\dagger Sz/\mathrm{Tr}S`$ for this test. Conversely, an admissible $`S`$ gives such a test via $`H=\mathrm{Diag}(\mathrm{diag}S)-S`$ and is a dual optimum by $`SC=0`$. The exposed optimal face has an extreme correlation matrix of rank at most two. A rank-one optimum gives zero gap, so only rank-two optima and dual slack of rank at most two matter for a positive gap.

The complex phase hull and its semidefinite liftings are established objects. The face-normal simulator is a sufficient construction for this specific mixing problem. This account makes no priority claim for the constant $`1/4`$ and the bound does not settle the conjectured tetrahedral optimum. [Sinjorgo, Sotirov and Anjos, *Cuts and semidefinite liftings for the complex cut polytope*](https://arxiv.org/abs/2402.04731) · [Harris et al., *Schur multipliers and mixed unitary maps*](https://arxiv.org/abs/1807.06491)
