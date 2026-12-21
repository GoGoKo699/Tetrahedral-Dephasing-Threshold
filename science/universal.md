# How much dephasing makes every four-path channel classical?

A four-path Schur channel multiplies each input entry by the corresponding entry of a complex positive semidefinite matrix $`C`$ with unit diagonal. Mixing it with complete dephasing with probability $`\lambda`$ leaves the populations intact and multiplies every off-diagonal coherence by the visibility $`1-\lambda`$.

**Theorem.** The least mixing weight that guarantees a classical phase simulation for **every** such channel is

```math
\lambda_4=1-\frac{\sqrt{3}}{2}\approx 0.133975.
```

The only channels requiring the full weight have rank-two Gram matrices whose four qubit rays form a regular Bloch tetrahedron. They are all equivalent up to rephasing and permuting the paths. In particular, [two controlled rotations on one pure bath qubit](model.md) already realize a worst case.

The simulator draws a joint vector of four phases independently of the input and applies the corresponding diagonal unitary. It can correlate the four phases arbitrarily. Equality of Schur matrices gives the same channel even on inputs entangled with a reference. This theorem concerns a single terminal channel. The [local readout and distance formula](witness.md) use the additional structure of the controlled pulses.

The proof below establishes existence at the sharp weight. It also explains why a [direct sampler](#a-direct-sampler-at-higher-noise) based on the same faces gives a different guarantee.

## From a channel to a support test

Let $`\mathcal{E}_4`$ be the complex positive semidefinite matrices with unit diagonal, and put

```math
\mathcal{F}_4=\mathrm{conv}\{zz^\dagger:|z_j|=1\}.
```

These compact convex sets are the allowed Schur matrices and the classically simulable ones, respectively. Complete dephasing has matrix $`I_4\in\mathcal{F}_4`$, obtained by independent fair signs. Write $`\lambda(C)`$ for the smallest $`\lambda\in[0,1]`$ such that $`(1-\lambda)C+\lambda I_4\in\mathcal{F}_4`$. Convexity gives simulation for every larger weight.

For a nonzero Hermitian test $`H`$ with zero diagonal, let $`h_E(H)`$ and $`h_F(H)`$ be the maxima of $`\mathrm{Tr}(HX)`$ over the two sets. These tests cover all support directions because diagonal terms contribute constants. Also $`h_E(H)>0`$, as $`I_4+tH`$ is feasible for sufficiently small positive $`t`$. Separation of compact convex sets gives

```math
\lambda_4=\sup_{C\in\mathcal{E}_4}\lambda(C)
=\sup_H \left(1-\frac{h_F(H)}{h_E(H)}\right).
```

Indeed, at visibility $`\alpha`$ the largest test score of any noisy channel is $`\alpha h_E(H)`$. Every such channel is simulable exactly when this is at most $`h_F(H)`$ for every test.

Scale the test so that $`h_E(H)=1`$. The semidefinite dual minimizes $`\sum_i y_i`$ over real $`y`$ subject to

```math
S=\mathrm{Diag}(y)-H\succeq 0.
```

The primal maximization has the strictly feasible point $`I_4`$ and the dual is feasible for sufficiently large constant $`y_i`$. [Strong duality and complementary slackness](../learning/WATROUS_BRIDGE.md#the-dual-test-for-four-paths) give an optimum with $`\mathrm{Tr}S=1`$ and $`SX=0`$ for **every** maximizing $`X`$. In fact $`\mathrm{Tr}(SX)=0`$ for each, and both factors are positive semidefinite. On the phase vectors we therefore have

```math
1-h_F(H)=\min_{|z_j|=1}z^\dagger S z.
```

We need one low-cost phase vector for each test. The vector may depend on the test. This reverses the perspective of the [balanced example](phase_geometry.md#the-sharp-polarization-and-a-boundary-simulator), where one fixed direction witnesses the need for noise. [Earlier work on the phase hull](../references/RELATED_WORK.md#the-uniform-mixing-problem) gives that same lower bound.

## Why a tetrahedron appears

Choose an extreme maximizing matrix $`C`$. This is possible because the maximizers form a face of the compact set $`\mathcal{E}_4`$. Write $`C=UU^\dagger`$ with $`d`$ independent columns and rows $`\langle u_i|`$ of norm one. Then $`SU=0`$.

The map $`B\mapsto\mathrm{diag}(UBU^\dagger)`$ on Hermitian $`d\times d`$ matrices is injective. Otherwise a nonzero kernel element would give two distinct feasible matrices $`U(I_d\pm tB)U^\dagger`$ averaging to $`C`$ for small positive $`t`$. Dimension counting gives $`d^2\le4`$. For $`d=1`$, $`C`$ already comes from a phase vector, so the cost vanishes.

For $`d=2`$, write $`|u_i\rangle\langle u_i|=(I_2+x_i\cdot\sigma)/2`$. Testing $`B=b_0 I_2+b\cdot\sigma`$ gives the four real numbers $`b_0+b\cdot x_i`$. Injectivity means the unit Bloch vectors $`x_i`$ are affinely independent. They span a tetrahedron of positive volume. No centering or tight-frame assumption is needed.

## Clip one coordinate

Index each face by its opposite vertex. Let $`n_i`$ be its outward unit normal, $`h_i=n_i\cdot x_j`$ for any $`j\ne i`$, and set

```math
H_i=h_i-n_i\cdot x_i>0,\qquad
q_i=\frac{1-h_i}{H_i}>0.
```

The plane through three distinct unit vectors cannot be tangent to the unit sphere, so $`h_i\lt1`$. Take a unit spinor $`\psi_i`$ along the **inward** direction $`-n_i`$. The vector

```math
v=\sqrt{\frac{2}{1-h_i}}\,U\psi_i
```

is in the kernel of $`S`$. By the qubit identity $`2|\langle u_j|\psi_i\rangle|^2=1-n_i\cdot x_j`$, its squared moduli are $`(1-n_i\cdot x_j)/(1-h_i)`$. The three face coordinates already have unit modulus. The remaining coordinate has modulus $`\sqrt{1+1/q_i}`$. Replace just that entry by its phase. Since $`Sv=0`$, the quadratic form on the resulting flat vector $`z^{(i)}`$ depends on a single diagonal entry.

```math
\begin{aligned}
(z^{(i)})^\dagger S z^{(i)}
&=S_{ii}\left(\sqrt{1+1/q_i}-1\right)^2\\
&=\frac{S_{ii}}{f(q_i)},\\
f(q)&=q\left(\sqrt q+\sqrt{1+q}\right)^2.
\end{aligned}
```

Average the four costs with weights proportional to $`f(q_i)`$. Since $`\sum_i S_{ii}=1`$,

```math
1-h_F(H)\le\min_i\frac{S_{ii}}{f(q_i)}
\le\frac{1}{\sum_i f(q_i)}.
```

## Control the four face distances

The barycentric coordinate of a point $`x`$ at vertex $`i`$ is $`(h_i-n_i\cdot x)/H_i`$. These affine functions sum to one everywhere, as they do at the four vertices. Evaluating at the origin gives $`\sum_i h_i/H_i=1`$ even when some terms are negative. At the incenter $`c`$, the coordinates are $`a_i=r/H_i`$ with $`r`$ the inradius. Consequently

```math
\sum_i q_i=\frac1r-1.
```

For completeness, project $`x_i-c`$ onto $`n_i`$. Its projected length is $`H_i-r`$. Using $`\sum_i a_i x_i=c`$ and unit vertex lengths gives

```math
\begin{aligned}
1-\|c\|_2^2
&=\sum_i a_i\|x_i-c\|_2^2\\
&\ge\sum_i a_i(H_i-r)^2\\
&=r^2\left(\sum_i a_i^{-1}-7\right)\\
&\ge 9r^2.
\end{aligned}
```

The last line uses $`\sum_i a_i^{-1}\ge16`$ by Cauchy–Schwarz. Hence $`r\le1/3`$. Equality requires $`c=0`$, every $`a_i=1/4`$, and equality in each projection. Then $`n_i=-x_i`$ and $`h_i=1/3`$, so all distinct pairs have dot product $`-1/3`$.

Thus the average $`q_i`$ is at least $`1/2`$. The function $`f`$ is increasing and strictly convex for $`q>0`$, as seen from its factors and

```math
f''(q)=4+\frac{8q^2+12q+3}{2\sqrt q(1+q)^{3/2}}.
```

By Jensen’s inequality, $`\sum_i f(q_i)\ge4f(1/2)`$. Substitution gives

```math
1-h_F(H)\le \frac1{4f(1/2)}
=1-\frac{\sqrt3}{2}.
```

This holds for every test, so every channel at visibility $`\sqrt3/2`$ belongs to $`\mathcal{F}_4`$. Compactness and finite-dimensional convexity guarantee a finite phase mixture. Finding the four test-dependent vectors above does not by itself give that mixture for a specified input matrix.

## Sharpness and all equality cases

In the [balanced pulse model](phase_geometry.md#the-sharp-polarization-and-a-boundary-simulator), full polarization gives $`C_*=I_4+(A+B+D)/\sqrt3`$. Mixing with $`I_4`$ scales the polarization by the visibility. The maximal simulable visibility is exactly $`\sqrt3/2`$, so the bound is sharp. The matrix $`C_*`$ has rank two and every off-diagonal squared modulus equals $`1/3`$. By the qubit overlap formula $`|\langle u_i|u_j\rangle|^2=(1+x_i\cdot x_j)/2`$, its rays form a regular tetrahedron.

All such tetrahedra are related by proper rotations after a possible relabeling, since exchanging two vertices reverses orientation. A proper rotation lifts to a common qubit unitary, which preserves the Gram matrix. Choices of spinor phases give diagonal unitary conjugations. These and permutations preserve both phase simulation and complete dephasing.

To rule out other maximizers, take **any** $`X`$ requiring the full weight. Its noisy image at visibility $`\alpha=\sqrt3/2`$ lies on the relative boundary of $`\mathcal{F}_4`$ in the unit-diagonal affine space. An interior point would allow slightly higher visibility. A supporting test $`H`$, normalized as above, obeys

```math
\alpha\le h_F(H)=\alpha\,\mathrm{Tr}(HX)\le\alpha.
```

So $`X`$ maximizes the same test over $`\mathcal{E}_4`$, and the entire upper-bound argument is tight. Its extreme maximizer $`C=UU^\dagger`$ must have a regular tetrahedron by the inradius equality. All $`q_i=1/2`$ and the minimum of the four clipping costs equals their average. Hence $`S_{ii}=1/4`$ for every $`i`$.

The regular rays sum to $`2I_2`$ as projectors, so $`P=C/2`$ is a rank-two projection. Let $`Q=I_4-P`$. Since $`SC=0`$, the slack is supported on $`Q`$. Factor $`2Q=VV^\dagger`$ with two columns. Its diagonal is one and its off-diagonal entries are the negatives of those of $`C`$. Thus the rows of $`V`$ also give regular tetrahedral rays. Their four projectors span the Hermitian two-by-two matrices, by the affine independence argument above.

Every Hermitian matrix supported on $`Q`$ has the form $`VBV^\dagger`$, so its diagonal determines it uniquely. The matrix $`Q/2`$ has the required diagonal. It follows that $`S=Q/2`$ and its kernel is exactly the range of $`P`$. Now $`SX=0`$ forces $`X=URU^\dagger`$ for a Hermitian $`R`$. The unit diagonal and the same injectivity for $`U`$ force $`R=I_2`$. This proves $`X=C`$, including when the original candidate was not assumed extreme.

## Recognizing the pulse family

For a rank-two tight frame $`C^2=2C`$, the spinor projectors sum to $`2I_2`$, so $`\sum_i x_i=0`$. Put $`a=(x_1+x_2)/2`$, $`b=(x_1+x_3)/2`$ and $`c=(x_1+x_4)/2`$. The four points are

```math
a+b+c,\quad a-b-c,\quad -a+b-c,\quad -a-b+c.
```

Subtracting the equal squared lengths shows that $`a,b,c`$ are pairwise orthogonal. Choose a right-handed coordinate system along these lines, completing missing directions if necessary. The four points are the images of one Bloch vector under the identity and three Pauli conjugations. The pulse model transposes the marker Gram matrix. Transposition preserves the phase hull by complex conjugation of each phase vector. Thus [pulse-family membership](phase_geometry.md) also decides simulation on this tight-frame class, after the corresponding phase changes and path permutations.

## A direct sampler at higher noise

For a supplied qubit frame there is a simple construction using the **outward** normals. It gives visibility $`1/(1+r)\ge3/4`$. The balanced channel has its own [four-setting sampler at the sharp threshold](phase_geometry.md#the-sharp-polarization-and-a-boundary-simulator).

For a nondegenerate tetrahedron let $`p_i`$ be the area of face $`i`$ divided by total surface area. The flux of a constant field through the closed surface gives $`\sum_i p_i n_i=0`$. Since $`h_i=n_i\cdot c+r`$, we have $`\sum_i p_i h_i=r`$. For a coplanar frame, use the two opposite normals of a containing plane with weights $`1/2`$, taking $`h_i`$ to be the common projection onto each normal and $`r=0`$. This includes lower-dimensional frames.

For each direction choose a spinor $`\phi_i`$ along $`n_i`$, and set $`t_i=1+h_i`$. Draw $`i`$ with probability $`p_i t_i/(1+r)`$, skipping zero terms. Conditional on $`i`$, draw four independent unit phases with means

```math
m_j(i)=\sqrt{2/t_i}\,\langle u_j|\phi_i\rangle.
```

The means have modulus at most one because $`1+x_j\cdot n_i\le t_i`$. Take the phase of the mean or its negative with probabilities $`(1\pm |m_j(i)|)/2`$, choosing any reference phase for a zero mean. Apply the resulting diagonal unitary. Since $`\sum_i p_i|\phi_i\rangle\langle\phi_i|=I_2/2`$, for $`j\ne k`$ the correlations are

```math
\begin{aligned}
\mathbb E[z_j\overline z_k]
&=\frac{2}{1+r}\sum_i p_i
\langle u_j|\phi_i\rangle\langle\phi_i|u_k\rangle\\
&=\frac{C_{jk}}{1+r}.
\end{aligned}
```

Omitted terms have zero overlaps. Every draw gives unit diagonal. This uses at most four directions and four binary phase choices, with no postselection.

For a general matrix, first decompose it into extreme points. This can be done by taking a nonzero kernel perturbation from the rank argument and extending in each direction until $`I_d+tB`$ is singular. Such a $`B`$ must be indefinite because the rows span and all its row expectations vanish. Mix the lower-rank endpoints to recover the original point and repeat until the diagonal map is injective. Injectivity suffices for extremality because any positive summands must be supported on the same range. Rank-one terms supply their own phases. Reduce each visibility to $`3/4`$ by further mixing with complete dephasing, then sample according to the decomposition. This gives the explicit universal weight $`1/4`$. No efficiency guarantee for exact preprocessing or a general sampler at the smaller sharp weight is assumed.

[Channel model](model.md) · [Related results](../references/RELATED_WORK.md) · [Reproduction](../verification/README.md)
