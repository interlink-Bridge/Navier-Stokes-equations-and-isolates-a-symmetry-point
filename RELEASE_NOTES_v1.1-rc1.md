# Release Notes — M3R-NOV-02 v1.1.0-rc1

**Date prepared:** 3 December 2026  
**Status:** Public GitHub pre-release authorized 3 December 2026; unreviewed mathematical research candidate  
**Prior public version:** v1.0, DOI `10.5281/zenodo.23063122`

## Purpose

This candidate reorganizes and expands the manuscript after editorial feedback identified difficulty following the problem, undefined terminology, and insufficiently assessable statements/derivations.

## Changes in the manuscript presentation

- Replaced the prior public-note title block and abstract with the current journal-manuscript title and a question-led abstract.
- Added three explicit research questions.
- Added definitions for the heat filter, covariance, deviatoric covariance, pointwise transfer, normalized alignment, and the two differentiation protocols.
- Stated the principal results as Theorem 3.1, Lemma 3.2, Theorem 3.3, and Corollary 3.4.
- Expanded the symmetry argument, finite Fourier evaluation, pressure calculation, fixed-scale derivative recipe, moving-path chain rule, and exact threshold analysis.
- Added author, funding, competing-interest, data/code availability, and AI-assisted research/writing statements.
- Preserved the family-specific and local-time claim boundary; no global regularity or blow-up claim is made.

## Verification assets

- The two symbolic replay scripts are unchanged from the archived public v1.0 release.
- Both scripts were re-executed on 3 December 2026 using Python 3.13.5 and SymPy 1.14.0; both exited with code 0.
- The two replay scripts are included under `verification/replay/`. Their current execution logs are attached to the GitHub pre-release.
- The revised LaTeX source compiled locally to an 8-page A4 PDF; cross-references resolved on the final pass.

These checks cover selected symbolic identities and threshold calculations. They do not establish that every proof step is correct, do not provide formal proof-assistant verification, and do not replace independent expert review.

## Version integrity

The historical Public v1.0 PDF remains at the repository root, and its DOI continues to identify only that prior artifact. This RC1 version has no DOI and is not a new Zenodo release. The GitHub pre-release packages the tagged sources, recompiled PDF, exact replay logs, and checksums.
