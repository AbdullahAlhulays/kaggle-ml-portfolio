# Quality review — December 6, 2026

This repository contains five public notebooks: two reconstructions and three new proposals. Eight restricted entries remain in a separate private collection. Exactly one canonical notebook exists per entry across the current trees. No public notebook is claimed as recovered original best-submission source.

## Checks actually performed

- All five public notebooks pass nbformat schema checks, Python 3.11 grammar/compilation checks and unresolved-global checks after IPython transformation.
- Notebook SHA-256 hashes match the provenance manifest. Execution outputs, execution counts and attachments are cleared; reproduction documents and dependency files are present.
- **27 public offline checks** exercise column-major RLE roundtrips, instance-metric edge cases, forecasting/hidden-camera/missing-window boundaries, shemagh geometry including empty detections, and both full deterministic agent workflows. The evidence reviewer also rejects invalid/non-string experiment identifiers.
- Exact Linux/Python 3.11 dependency resolution was performed using package metadata. Lightweight checks ran locally on Python 3.14; Python 3.11 syntax compatibility was checked separately. This does not certify a complete Python 3.11/CUDA training installation.
- Secret scans cover the working release and all reachable commits in its clean public Git history. Restricted notebook fingerprints and distinctive code-cell comparisons found no matches in the reviewed public histories. This is a bounded automated review, not proof that arbitrary transformed copies could never exist elsewhere.
- Notebook README links, rules/competition pages and public Kaggle-copy destinations were checked. HTTP success verifies reachability, not dataset access or execution lineage.

## Improvements from final review

Replaced shared boilerplate with project-specific problem statements, methods, data contracts, runtime controls, artifacts, skills and evaluation limits. Dependency installation is explicit opt-in in notebooks. Offline agent workflows require neither Google ADK nor API credentials. Historical account positions are labeled dated snapshots rather than attributed ranks. Public Kaggle copies are earlier snapshots; do not assume byte-identical execution with this GitHub revision.

## Verification boundary

No competition models were trained, no competition-data inference or GPU job ran, no predictions were submitted and no live LLM calls were made. The deterministic agent workflows and synthetic geometry/masking tests were executed; their success is not a leaderboard result or proof of general model safety.

Madinah uses synthetic masking and local reference-normalized MAE, not the exact organizer generator/official normalization. Dal's validation also informs detector early stopping; its two-stage geometry path is not cross-fitted and its combined metric is a development estimate. Sartorius is an untrained proposal. Full environment installation, actual data compatibility, runtime sizing and new measured model performance remain future deliberate verification work.
