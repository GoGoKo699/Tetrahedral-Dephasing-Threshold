# Reproduce the finite checks

Run this command from the repository root with Python 3.8 or later. Only the standard library is used.

```bash
python3 verification/run_all.py
```

A successful run prints six lines beginning with `PASS`. The deterministic seed is 20261203 and the absolute tolerance is $`2\times10^{-12}`$.

| Check | What is compared |
| --- | --- |
| Boundary phases | [Four-signal check](check_boundary.py) tests the Gram factorization, inverse, phase conventions, orthogonal signals and recovery in the [boundary proof](../science/boundary.md). |
| Pulse model | The pulse-derived Gram matrices agree with their Pauli forms. Four twirl images reconstruct the balanced boundary channel. |
| Directional tests | Explicit phase vectors attain the support in 52 directions. Additional phase samples obey the support bound. The two local readout blocks reproduce the desired observable. |
| Outward normals | Enumerating all face and binary phase choices reconstructs the predicted correlations on the regular tetrahedron and 48 seeded qubit frames. The coplanar square and coincident rays test degeneracy and a zero-probability direction. |
| Inward normals | For the 49 nondegenerate frames, 40 of which exclude the origin, signed barycentric coordinates sum to one. The code projects onto the Gram kernel, constructs three positive trace-one slacks per frame and checks the four individual clipping costs and their weighted bound. |
| Equality | At the regular frame, the normalized complementary projection saturates all four costs. The projector Gram matrices in both complementary spaces have unit diagonal and constant off-diagonal entries $`1/3`$, so each has full rank. |

These double-precision checks detect errors in conventions, normal orientation, normalization and the distinction between clipping and sampling. The [support calculation](../science/phase_geometry.md), [measurement argument](../science/witness.md) and [universal theorem](../science/universal.md) prove the statements for continuous families, including uniqueness among nonextreme candidates.
