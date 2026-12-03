# Reproducibility and boundaries

`check_thresholds.py` is a small, **exact, deterministic** SymPy check of the displayed rational threshold functions, their derivatives, endpoint limits, the Sturm root count, and rational enclosures. It was tested locally before adding it to this branch.

This script does **not** reconstruct the nonlinear Navier–Stokes time derivative from the trigonometric initial data and does **not** replace the two fuller replay scripts in the original v1.0 verification bundle.

Original full replays (archived in the locally prepared 1.1.0-rc1 candidate ZIP; pending synchronization here):

- `independent_symbolic_verification.py`
- `r2_theorem_line_audit.py`

The archive at https://doi.org/10.5281/zenodo.23063122 is the older v1.0 artifact and is **not** a DOI for this review branch.

Neither local SymPy results nor CI success are independent peer review, proof-assistant verification, or proof of arbitrary-data global Navier–Stokes regularity.
