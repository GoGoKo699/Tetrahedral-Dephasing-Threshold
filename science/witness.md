# Optimal readout for classical phase noise

Let $`K`$ be the [classical phase body](phase_geometry.md) and $`h(n)=\max_{w\in K}n\cdot w`$ its support function. Write $`\mathcal{R}_{\mathrm{phase}}`$ for mixtures of diagonal-unitary channels on the two path qubits. For the [controlled-pulse model](model.md), the exact unhalved diamond distance is

```math
\inf_{\mathcal{R}\in\mathcal{R}_{\mathrm{phase}}}\|\mathcal{E}_v-\mathcal{R}\|_\diamond
=\mathrm{dist}_2(v,K).
```

## Match the two bounds

Choose a nearest point $`v_*`$ in $`K`$ and put $`d=\|v-v_*\|_2`$. If $`d=0`$, the channel belongs to the classical phase class. Otherwise set $`n=(v-v_*)/d`$. The nearest-point condition gives $`h(n)=n\cdot v_*`$.

Prepare the product state $`|+\rangle|+\rangle`$. Its output under $`\mathcal{E}_v`$ is $`C_v/4=(I+v_x A+v_y B+v_z D)/4`$. Since $`A=Y\otimes I`$, $`B=Z\otimes Y`$ and $`D=X\otimes Y`$ square to the identity and pairwise anticommute, the following operator is a projector for every unit $`n`$.

```math
P_n=\frac{I+n_x A+n_y B+n_z D}{2}.
```

Its acceptance probability is $`(1+n\cdot v)/2`$. For any mixture of diagonal-unitary channels, the same input yields an expectation vector in $`K`$, so the acceptance probability is at most $`(1+h(n))/2`$. Multiplying their probability gap by two gives a trace-norm separation of at least $`d`$, and hence the diamond lower bound.

For the upper bound, keep the two controlled pulses and replace the bath state $`\rho_v`$ by $`\rho_{v_*}`$. This realizes the classical channel $`\mathcal{E}_{v_*}`$. For every input, including one entangled with an untouched reference, the joint interaction and bath trace are a fixed channel on the input and bath. The output trace-norm difference is therefore at most $`\|\rho_v-\rho_{v_*}\|_1=d`$. This matches the lower bound.

## Read out with one bit of feed-forward

Measure $`Y`$ on path qubit 2 and record the sign $`t`$. Then measure path qubit 1 along the unit axis $`(t n_z,n_x,t n_y)`$ in $`(X,Y,Z)`$ coordinates. Accept on a positive outcome on path qubit 1. The observable $`n_x A+n_y B+n_z D`$ has precisely those two first-qubit blocks in the second qubit's $`Y`$ basis, so the induced effect is $`P_n`$. Both branches run to completion and every trial contributes an outcome.

For the fixed $`|++\rangle`$ input and the pair $`\mathcal{E}_v,\mathcal{E}_{v_*}`$, simultaneous local measurements, or any one-way measurement from path qubit 1 to path qubit 2, attain at most

```math
\frac{d}{2}\max\!\left\{|n_x|,\sqrt{n_y^2+n_z^2}\right\}
```

in total variation. To see this, write a first-qubit POVM effect as $`u_s(I+a_s\cdot \sigma)`$ and a conditional second-qubit effect as $`w_{t|s}(I+b_{t|s}\cdot\sigma)`$. The Bloch vectors have length at most one, the weights in each POVM sum to one, and their weighted Bloch vectors sum to zero. The difference in outcome probabilities, divided by $`d u_s w_{t|s}`$ on each nonzero-weight outcome, is

```math
n_x a_{s,y}+b_{t|s,y}(n_y a_{s,z}+n_z a_{s,x}).
```

For fixed $`s`$, average the absolute value over $`t`$. Convexity in $`b_{t|s,y}`$ and its conditional mean of zero bound the average by the mean of the two endpoint values at $`b_{t|s,y}=\pm 1`$. This mean is $`\max(|n_x a_{s,y}|,|n_y a_{s,z}+n_z a_{s,x}|)`$. Taking the first-qubit average gives the displayed bound. Shared randomness and classical processing preserve the upper bound. Measuring $`Y`$ on path qubit 1 attains the first term. Measuring $`Y`$ on path qubit 2 and a fixed axis proportional to $`n_z X+n_y Z`$ on path qubit 1 attains the second term whenever it is nonzero. Second-to-first feed-forward attains total variation $`d/2`$, strictly larger when both terms are nonzero. This comparison uses the stated input and channel pair.

[Finite data and calibrated pulse errors](finite_data.md)
