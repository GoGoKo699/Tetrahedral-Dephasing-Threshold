# Tetrahedral Dephasing Threshold

**When can classical phase noise reproduce the effect of one hidden qubit?** Two path qubits coherently control orthogonal Pauli rotations on the bath. Tracing out the bath gives a four-path dephasing channel. Its classical phase model may correlate all four basis phases arbitrarily.

For a bath polarized equally along the three pulse-frame axes, a classical phase mixture exists exactly up to polarization $`\sqrt3/2`$. At the threshold, the simulator draws uniformly from four explicit phase settings. Above it, prepare the product state $`|+\rangle|+\rangle`$, measure $`Y`$ on the second path qubit, and use that result to choose the readout axis of the first. Every run yields a binary outcome. This test attains the distance to the closest classical phase channel.

## Main results

| Question | Result |
| --- | --- |
| Which bath polarizations admit a joint phase model? | The [exact convex body](science/phase_geometry.md) is given by an explicit support function for every direction. Its largest centered ball has radius $`\sqrt3/2`$. |
| How far outside the phase model is a channel? | Its [unhalved diamond distance](science/witness.md) equals the Euclidean distance from the polarization to the classical body. |
| What if the phase noise is additive across the two windows? | The [classical body](science/phase_geometry.md#separate-phases-in-the-two-windows) is the unit disk $`v_y=0`$ in the bath coordinates of the pulse model. |
| How many shots does certification take? | At unhalved diamond gap $`\epsilon`$ and error probability $`\delta`$, the [minimax shot count](science/finite_data.md) has order $`\epsilon^{-2}\log(1/\delta)`$ for fresh baths and calibrated pulses. |
| How much complete dephasing suffices for arbitrary four-path channel simulation? | The [universal mixing weight](science/universal.md) lies between $`1-\sqrt3/2`$ and $`1/4`$. The lower endpoint is sharp over rank-two tight-frame correlations. |

## Read the science

Start with the [controlled-pulse model](science/model.md). The [phase geometry](science/phase_geometry.md) constructs the simulator and derives its boundary. The [measurement proof](science/witness.md) matches the channel distance and isolates the role of readout order for the fixed product probe. The [finite-data analysis](science/finite_data.md) gives confidence and pulse-error margins. The [four-path extension](science/universal.md) gives a simulator beyond the controlled-pulse family and formulates the remaining optimization. [Related work](references/RELATED_WORK.md) identifies the earlier tetrahedral example and the inherited tools.

## Learn the project

The [30-milestone map](learning/MILESTONES.md) connects the prerequisites to the full argument. Follow it alongside the [Watrous bridge](learning/WATROUS_BRIDGE.md), which links Schur channels and quantum discrimination to the pulse model. The [LLM reading guide](llms.txt) points to the source for each statement.

## Reproduce the finite checks

```bash
python3 verification/run_all.py
```

The [verification notes](verification/README.md) describe the finite checks and their scope.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
