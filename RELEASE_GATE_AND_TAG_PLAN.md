# Review branch admission and tag plan

**Date:** 2026-12-03. **State:** Public pre-release approved by author; final research certification and future v1.1.0 remain HOLD.

## Existing repository and immutable historical reference

- Public repo: https://github.com/interlink-Bridge/Navier-Stokes-equations-and-isolates-a-symmetry-point
- Historical PDF is in `main`, from commit `7fde0e265ace73deee026ae505c55b64ff9e07ed`.
- Earlier technical note DOI: https://doi.org/10.5281/zenodo.23063122 (**public v1.0 only**).
- Current draft PR: https://github.com/interlink-Bridge/Navier-Stokes-equations-and-isolates-a-symmetry-point/pull/1

## Tag references — verified and immutable

- `v1.0.0-public`: **issued** on the historical PDF commit.
- `v1.1.0-rc1`: **issued** on the tested exact replay and LaTeX source commit `c1d892b3ebc81148804c58f0a88838e8a785f790`.
- `v1.1.0`: reserved for a future separately approved release; do not create now.

Tags must reference exact commit SHAs, not branches that may move. No re-tagging of an already published version.

## Artifacts and provenance

- `paper/main.pdf` — generated from tagged LaTeX by CI and attached to the pre-release, not stored in Git.
- `verification/replay/independent_symbolic_verification.py` — present in tag and hash-checked.
- `verification/replay/r2_theorem_line_audit.py` — present in tag and hash-checked.
- The pre-release workflow generates reproducible test logs and SHA-256 checksums for published assets.
- The review candidate manuscript is compared to the locally compiled eight-page PDF; GitHub CI independently rebuilds.

## Admission checklist

- [x] New review branch created without changing `main`.
- [x] Revised LaTeX source staged.
- [x] Claim boundaries, citation and editorial context documented.
- [x] Exact rational-threshold CI test added (this is not full mathematical verification).
- [x] Draft PR opened, not merged.
- [x] Both original field-level replays restored byte-identically. The compiled PDF is produced by CI as an artifact, not committed to Git.
- [x] CI for final tagged candidate completed both original replays, additional threshold check, and built the PDF artifact.
- [x] CI PDF extracted text and page count compared with local copy. Copyright notice remains all-rights-reserved, not an open-source license.
- [x] Explicit author instruction to publish the RC1 GitHub state on 2026-12-03.

**Unresolved: Independent external mathematical evaluation and any later journal submission or final v1.1.0 release.** No manuscript is represented as accepted, formally verified, or a proof of global regularity.
