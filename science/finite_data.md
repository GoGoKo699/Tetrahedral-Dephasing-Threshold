# Finite data and calibrated pulse errors

The [controlled-pulse model](model.md) uses a fresh bath qubit of the same state on every call. The [phase geometry](phase_geometry.md) defines the compact convex body $`K`$. The [channel witness](witness.md) measures a separating direction using only the path qubits.

## Identify a fixed gap with finite data

Consider the ideal-model test $`v\in K`$ versus $`\mathrm{dist}_2(v,K)\ge\epsilon`$, with both error probabilities at most $`\delta\lt 1/4`$. On a new $`|++\rangle`$ input, estimate one of $`A=Y\otimes I`$, $`B=Z\otimes Y`$, or $`D=X\otimes Y`$ by local Pauli measurements and take the product of the relevant signs. Its mean under $`\mathcal{E}_v`$ is the corresponding component of $`v`$. Use

```math
m=\left\lceil\frac{54}{\epsilon^2}\ln\frac{6}{\delta}\right\rceil
```

independent trials per component. [Hoeffding's inequality](https://doi.org/10.1080/01621459.1963.10500830) and a union bound give $`\|\hat v-v\|_2\le\epsilon/3`$ with probability at least $`1-\delta`$. Declare a gap if $`\mathrm{dist}_2(\hat v,K)>\epsilon/2`$. Distance to a closed set is 1-Lipschitz, so this rule has the claimed error bound under both hypotheses. A finite computation can use a distance error of at most $`\epsilon/12`$ and the same threshold.

This shot order is optimal at small $`\epsilon`$. Put $`n=(1,1,1)/\sqrt3`$, $`r_0=\sqrt3/2`$, $`v_0=r_0 n`$, and $`v_1=(r_0+\epsilon)n`$. The exact boundary in this direction implies $`v_0\in K`$ and $`\mathrm{dist}_2(v_1,K)=\epsilon`$. Take $`0\lt\epsilon\le(1-r_0)/2`$. Any $`N`$-call protocol, including one with adaptive controls or input entanglement across calls, maps the two possible product bath states to its final decision by the same channel. [Relative entropy monotonicity](https://doi.org/10.1007/BF01609396) gives

```math
N D(\rho_{v_0}\Vert\rho_{v_1})
\ge (1-2\delta)\ln\frac{1-\delta}{\delta}.
```

The bath states commute. For probabilities $`p_i=(1+n\cdot v_i)/2`$, the relative entropy is the Bernoulli relative entropy. Bounding it by the chi-square divergence gives

```math
D(\rho_{v_0}\Vert\rho_{v_1})
\le \frac{(p_1-p_0)^2}{p_1(1-p_1)}
=\frac{\epsilon^2}{1-(r_0+\epsilon)^2}.
```

Thus the minimax number of channel uses is $`\Theta(\epsilon^{-2}\log(1/\delta))`$ in this regime. The upper bound uses fresh product probes, counts every call and needs no bath readout.

## Certify an implemented channel

Let $`a=(\langle A\rangle,\langle B\rangle,\langle D\rangle)`$ be the expectation vector for the actual output of $`|++\rangle`$ from a channel $`\widetilde{\mathcal{E}}`$. The same three observables always give a lower bound on its unhalved distance from the phase class.

```math
\inf_{\mathcal{R}\in\mathcal{R}_{\mathrm{phase}}}\|\widetilde{\mathcal{E}}-\mathcal{R}\|_\diamond
\ge \mathrm{dist}_2(a,K).
```

Indeed, for unit $`n`$ the norm of $`n_x A+n_y B+n_z D`$ is one, and every classical phase output obeys $`n\cdot a\le h(n)`$. Maximize the violation over $`\|n\|_2\le1`$. With $`m`$ shots per component, a confidence radius is $`b=\sqrt{6\ln(6/\delta)/m}`$. The experiment certifies a distance of at least $`\max\{0,\mathrm{dist}_2(\hat a,K)-b\}`$ with confidence $`1-\delta`$. If calibration bounds the Euclidean bias of the three estimated means by $`b_{\mathrm{cal}}`$, subtract $`b_{\mathrm{cal}}`$ as well. This bound applies to the implemented channel under the stated preparation and readout assumptions.

For a calibration-based guarantee before collecting data, let $`W`$ be the ideal joint path–bath unitary and $`\widetilde W`$ the actual joint unitary. After any calibrated deterministic path phase correction, assume $`\|\widetilde W-W\|_{\mathrm{op}}\le e`$. With a common bath input, add and subtract one Stinespring term and take the output partial trace. This gives

```math
\|\widetilde{\mathcal{E}}-\mathcal{E}_v\|_\diamond\le 2e,
\qquad \|a-v\|_2\le 2e.
```

The second inequality follows by testing the first on $`|++\rangle`$ and observables of the form $`n_x A+n_y B+n_z D`$ with unit $`n`$. Both the actual channel distance and the observable lower bound are at least $`\mathrm{dist}_2(v,K)-2e`$. Deterministic diagonal phases preserve the comparison class. Compensating phases of the form $`d_a^{(1)}d_b^{(2)}`$ uses a local phase gate on each path. For separately calibrated controlled pulses with operator errors $`e_1,e_2`$, telescoping gives $`e\le e_1+e_2`$.

For example, compare an intended active branch $`i\sigma_n`$ with $`e^{i(\pi+\eta)\sigma_m/2}`$, where $`\eta`$ is the pulse angle error and $`\vartheta`$ the angle between the two unit axes. In this phase convention the operator error of that branch is

```math
\sqrt{2-2\cos(\eta/2)\cos\vartheta}
\le 2\left|\sin(\eta/4)\right|+2\left|\sin(\vartheta/2)\right|.
```

These estimates give a guaranteed witness margin under bounded pulse error. The observed distance bound remains valid with a smaller margin when the error is larger than expected, provided the stated preparation and readout calibration holds.
