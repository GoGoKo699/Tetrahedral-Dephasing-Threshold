# Tetrahedral Dephasing Threshold

**How much complete dephasing makes every four-path dephasing channel reproducible by classical phases?** The exact worst-case weight is **$`1-\sqrt3/2`$, about 13.40%**. Only a regular tetrahedron of four qubit rays needs that much, up to path relabeling and rephasing.

Here a channel preserves each path population and multiplies each off-diagonal entry by a complex coefficient. Complete dephasing sets those entries to zero. At the threshold, every channel can retain $`\sqrt3/2`$ of each original coherence factor and still admit a classical simulator. It draws four jointly distributed phases independently of the input and applies the corresponding diagonal unitary.

Two path qubits and one hidden bath qubit realize the worst case. The paths control two orthogonal Pauli rotations. For a bath polarized equally along the three pulse-frame axes, a uniform draw from four explicit phase settings simulates the channel at polarization $`\sqrt3/2`$. Above it, prepare $`|++\rangle`$, measure $`Y`$ on the second path qubit, and use its sign to choose the readout axis on the first. Every run counts. This test attains the distance to the closest classical phase channel.

## Main results

| Question | Result |
| --- | --- |
| Why is no four-path Schur channel harder to simulate? | The [universal theorem and equality proof](science/universal.md) bound every linear test by changing just one coordinate of a vector obtained from a tetrahedron face. |
| How can I draw phases explicitly? | The [balanced sampler](science/phase_geometry.md#the-sharp-polarization-and-a-boundary-simulator) attains the sharp threshold. A [general sampler](science/universal.md#a-direct-sampler-at-higher-noise) uses a frame decomposition, a face choice and four binary phase draws at dephasing weight $`1/4`$. The sharp universal theorem proves existence without an efficient decomposition guarantee. |
| Which bath polarizations admit a joint phase model? | The [classical body](science/phase_geometry.md) has an explicit support function and inradius $`\sqrt3/2`$. Requiring additive phases across the two windows reduces the body to the [unit disk](science/phase_geometry.md#separate-phases-in-the-two-windows) in $`v_y=0`$. |
| How large is the separation in the pulse model? | The [unhalved diamond distance](science/witness.md) equals the Euclidean distance from the polarization to the classical body. |
| How much data does certification take? | For small diamond gap $`\epsilon`$ and error probability $`\delta`$, the [minimax shot count](science/finite_data.md) has order $`\epsilon^{-2}\log(1/\delta)`$ with fresh baths and calibrated pulses. |

## Which phases can a bath reveal?

At the regular tetrahedral threshold, **every simulator uses the same four phase settings with equal weights**, up to global phase and splitting a setting into repeated outcomes. The [uniqueness proof](science/boundary.md) turns exact recovery into perfect discrimination of four orthogonal bath signals. Whenever recovery is possible, two classical bits to the system receiver are necessary and sufficient.

[Tetrahedral Environment Erasure](https://github.com/GoGoKo699/Tetrahedral-Environment-Erasure) studies what it costs to read this record when two observers hold separate fragments. For the [split realization](https://github.com/GoGoKo699/Tetrahedral-Environment-Erasure/blob/9d0ecf08beb4b6d8d5594155d53ed6dc32e4e237/science/split-records.md), four messages between them suffice with a shared qubit pair whose larger Schmidt probability is about 0.746208. Neither one-way order works there. Whether 0.75 suffices with interaction remains open.

## Read the science

For the sharp guarantee, go to [the four-path proof](science/universal.md). For the experiment, start with the [controlled-pulse model](science/model.md), then follow the [phase geometry](science/phase_geometry.md), [local readout](science/witness.md) and [finite-data analysis](science/finite_data.md). [Related work](references/RELATED_WORK.md) places the worst-case question alongside earlier tetrahedral examples, fixed tests and phase-mixture criteria.

## Learn the project

The [30-milestone map](learning/MILESTONES.md) connects the prerequisites to the full argument. The [Watrous bridge](learning/WATROUS_BRIDGE.md) develops the channel, measurement and semidefinite duality background. The [LLM reading guide](llms.txt) points to the source for each statement.

## Reproduce the finite checks

```bash
python3 verification/run_all.py
```

The [verification notes](verification/README.md) describe the checks and their scope.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
