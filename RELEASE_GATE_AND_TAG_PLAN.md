# Review branch admission and tag plan

**Date:** 2026-12-03. **State:** DRAFT / HOLD.

## Existing repository and immutable historical reference

- Public repo: https://github.com/interlink-Bridge/Navier-Stokes-equations-and-isolates-a-symmetry-point
- Historical PDF is in `main`, from commit `7fde0e265ace73deee026ae505c55b64ff9e07ed`.
- Earlier technical note DOI: https://doi.org/10.5281/zenodo.23063122 (**public v1.0 only**).
- Current draft PR: https://github.com/interlink-Bridge/Navier-Stokes-equations-and-isolates-a-symmetry-point/pull/1

## Intended tag names — not issued yet

- `v1.0.0-public`: only if preserving the historical public-PDF commit as a distinct tag is desirable.
- `v1.1.0-rc1`: tag the **final verified review-candidate commit**, after the complete manuscript and verification files have been synchronized and checked.
- `v1.1.0`: reserved for a future separately approved release; do not create now.

Tags must reference exact commit SHAs, not branches that may move. No re-tagging of an already published version.

## Outstanding files before RC tag

- `paper/main.pdf` — eight-page revised PDF.
- `verification/replay/independent_symbolic_verification.py`.
- `verification/replay/r2_theorem_line_audit.py`.
- Reproducible outputs and final SHA-256 manifest.
- Human comparison against the offline complete review package.

## Admission checklist

- [x] New review branch created without changing `main`.
- [x] Revised LaTeX source staged.
- [x] Claim boundaries, citation and editorial context documented.
- [x] Exact rational-threshold CI test added (this is not full mathematical verification).
- [x] Draft PR opened, not merged.
- [x] Both original field-level replays restored byte-identically. The compiled PDF is produced by CI as an artifact, not committed to Git.
- [ ] CI for final PR head completes both original replays, additional threshold check, and builds PDF artifact successfully.
- [ ] Compare compiled CI PDF to local source; review licensing and branch content.
- [ ] Explicit author approval for RC tag and release.

**No manuscript is represented as accepted, formally verified, or a proof of global regularity.**
