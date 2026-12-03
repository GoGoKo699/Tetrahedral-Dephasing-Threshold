# Reproduce the finite checks

From the repository root, run:

```bash
python3 verification/run_all.py
```

The standard-library verifier checks the pulse-derived Gram matrices against their Pauli forms and reconstructs the balanced threshold from the four phase settings. It constructs attaining flat vectors in both support-function regimes, tests independent phase draws against the bound and compares the local readout blocks with the proposed observable. It also enumerates all face and phase-sign outcomes of the general simulator on the regular tetrahedron and 48 seeded qubit frames.

The tests use double-precision arithmetic with a numerical tolerance. The full [support proof](../science/phase_geometry.md), [witness proof](../science/witness.md) and [four-path bound](../science/universal.md) establish the continuous and uniform claims.
