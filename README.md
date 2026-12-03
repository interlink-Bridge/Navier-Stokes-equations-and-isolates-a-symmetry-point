# M3R-NOV-02 — GitHub Review Candidate v1.1.0-rc1

> **Status: public research preview v1.1.0-rc1, pending independent scientific review; not a journal acceptance, formal verification, or global-regularity claim.**
>
> This repository contains an expanded and reorganized manuscript prepared after editorial feedback requesting a clearer problem statement, defined terminology, and assessable mathematical derivations. It is not peer reviewed, not proof-assistant verified, and not an independent certification of the complete argument.

## Current manuscript

**Symmetry-Locked Alignment and Dual-Protocol Transfer Thresholds in a Periodic 3D Navier–Stokes Family**  
**Author:** Alexanja Senke  
**ORCID:** [0009-0005-7785-9846](https://orcid.org/0009-0005-7785-9846)  
**Correspondence:** alexanjagt5s@proton.me  
**Candidate version:** `1.1.0-rc1` (3 December 2026)

The revised manuscript asks three specific questions about one explicit smooth periodic divergence-free initial family for the three-dimensional incompressible Navier–Stokes equations:

1. Whether normalized Gaussian-filtered stress–strain alignment remains saturated for a nonempty physical-time interval at each individually fixed positive heat scale.
2. How the sign of the initial pointwise transfer derivative differs between a calorically matched moving heat-parameter path and differentiation at fixed heat parameter.
3. Whether initial growth of the unfiltered strain amplitude can coexist with decay of the moving-path transfer derivative, and for which family-specific parameter range.

The paper defines the observables and both differentiation protocols, states the results as theorems and a lemma, and provides the derivations. All claims remain specific to the stated family and local/initial-time setting.

## Claim boundary

This work does **not** claim:

- global regularity for arbitrary three-dimensional Navier–Stokes solutions;
- finite-time singularity formation or blow-up;
- a solution of the Millennium Prize problem;
- a universal critical Reynolds-number threshold;
- heat-scale-uniform persistence of alignment;
- worldwide novelty or priority;
- independent line-by-line certification or peer review.

See [`CLAIM_BOUNDARY.md`](CLAIM_BOUNDARY.md) and [`VERIFICATION_STATUS.md`](VERIFICATION_STATUS.md).

## Reproducibility

The tagged GitHub source contains both original symbolic replay scripts, copied byte-identically from the local candidate ZIP and verified against their Git blob hashes:

- `verification/replay/independent_symbolic_verification.py`
- `verification/replay/r2_theorem_line_audit.py`

They check selected algebraic components: divergence freedom, the pressure Poisson identity and Hessian, initial covariance, both protocol derivatives, the degree-10 Sturm root count, and rational enclosures. The scripts are inherited unchanged from public v1.0. Their successful execution is **not** a proof-assistant verification or a substitute for checking every logical step of the manuscript.

The **current branch has an executable exact rational-threshold check**:

```bash
python -m pip install -r requirements-verification.txt
make verify
```

This checks the explicit rational threshold formulas, their derivatives, the exact Sturm count and rational brackets. It does **not** reconstruct all identities from the initial velocity field. The complete original replay scripts are now versioned under `verification/replay/`. GitHub Actions executes them and saves replay outputs as run artifacts. It also compiles `paper/main.tex` and publishes the eight-page PDF as a run artifact. To compile locally: `make pdf` (LaTeX and latexmk required).

## Version history and DOI

The prior public v1.0 PDF remains at the repository root; the original v1.0 bundle remains an independent historical archive. Its DOI `10.5281/zenodo.23063122` identifies **that earlier Public v1.0 technical note only**. This `1.1.0-rc1` review candidate has no DOI and must not be cited as though it were the archived v1.0 artifact.

The versioned candidate has an immutable Git tag; a GitHub **pre-release** is authorized for public scrutiny and is built from that tag. No new Zenodo record or DOI has been created. A final version or Zenodo record remains subject to separate review and explicit author approval.

## Repository structure

- `paper/main.tex` — current review-candidate manuscript source.
- `paper/main.pdf` — not stored in Git; reproducibly compiled from `paper/main.tex` by GitHub Actions and downloadable as an Actions artifact.
- `CLAIM_BOUNDARY.md` — current review-scope claims and non-claims.
- `VERIFICATION_STATUS.md` — what was and was not checked.
- [`verification/check_thresholds.py`](verification/check_thresholds.py) — the new exact, executable threshold-level check.
- `verification/replay/` — original full field-level replay scripts, byte-identical with archived public files.
- `M3R_NOV_02_Public_v1_0_DOI_23063122.pdf` — existing public v1.0 artifact on the default branch.
- `CITATION.cff` — metadata for this candidate; no DOI assigned.
- `VERSION_AND_DOI.md` — version/DOI separation.
- The separate GitHub pre-release contains a SHA-256 checksum file for its compiled PDF, tagged source archive, and replay logs. Git object IDs preserve the source commit.

Private correspondence, editor letters, unpublished internal M3R branches, protected master manuscripts, and exploratory artifacts are intentionally excluded.
