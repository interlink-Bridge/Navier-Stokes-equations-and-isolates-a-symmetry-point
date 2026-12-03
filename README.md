# M3R-NOV-02 — GitHub Review Candidate v1.1.0-rc1

 > **Status: public review branch; not a journal acceptance, GitHub Release, or new Zenodo version.**
>
> This package contains an expanded and reorganized manuscript prepared after editorial feedback requesting a clearer problem statement, defined terminology, and assessable mathematical derivations. It is not peer reviewed, not proof-assistant verified, and not an independent certification of the complete argument.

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

The full locally prepared candidate ZIP includes two exact symbolic replay scripts (the scripts are pending synchronization to this review branch):

- `verification/replay/independent_symbolic_verification.py`
- `verification/replay/r2_theorem_line_audit.py`

They check selected algebraic components: divergence freedom, the pressure Poisson identity and Hessian, initial covariance, both protocol derivatives, the degree-10 Sturm root count, and rational enclosures. The scripts are inherited unchanged from public v1.0. Their successful execution is **not** a proof-assistant verification or a substitute for checking every logical step of the manuscript.

Local execution logs are included in the offline candidate ZIP. To compile this branch's manuscript, run `latexmk -pdf -interaction=nonstopmode paper/main.tex` (LaTeX distribution required). The complete verification bundle is available via the v1.0 Zenodo DOI and will be synchronized separately.

## Version history and DOI

The prior public v1.0 PDF remains at the repository root; the complete original v1.0 bundle is retained in the downloadable review-candidate package, not yet mirrored here. Its DOI `10.5281/zenodo.23063122` identifies **that earlier Public v1.0 technical note only**. This `1.1.0-rc1` review candidate has no DOI and must not be cited as though it were the archived v1.0 artifact.

No new Zenodo record or public release has been created by preparing this package. A new version/record should be made only after author approval and the appropriate review of this candidate.

## Repository structure

- `paper/main.tex` — current review-candidate manuscript source.
- `paper/main.pdf` — locally compiled review copy.
- `CLAIM_BOUNDARY.md` — current review-scope claims and non-claims.
- `VERIFICATION_STATUS.md` — what was and was not checked.
- `verification/replay/` — included in the offline review-candidate ZIP; pending synchronization here.
- `M3R_NOV_02_Public_v1_0_DOI_23063122.pdf` — existing public v1.0 artifact on the default branch.
- `CITATION.cff` — metadata for this candidate; no DOI assigned.
- `VERSION_AND_DOI.md` — version/DOI separation.
- `SHA256_MANIFEST.txt` — integrity manifest for this package (the manifest does not hash itself).

Private correspondence, editor letters, unpublished internal M3R branches, protected master manuscripts, and exploratory artifacts are intentionally excluded.
