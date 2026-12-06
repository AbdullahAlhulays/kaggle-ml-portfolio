# Agents capstone: evidence-grounded experiment reviewer

Review experiment claims without confusing historical leaderboard references with measured validation or proven execution lineage. This is a proposed evidence-review workflow; it is not a submitted or awarded capstone.

**Implementation: New proposed solution.** Prepared with coding assistance on December 6, 2026. This portfolio edition is not presented as original historical submission source. Offline deterministic workflows were executed successfully; optional live models were not called.

[Notebook](notebooks/solution.ipynb) · [Competition](https://www.kaggle.com/competitions/vibecoding-agents-capstone-project) · [Rules](https://www.kaggle.com/competitions/vibecoding-agents-capstone-project/rules) · [Kaggle copy](https://www.kaggle.com/code/abdullahhalees/portfolio-agents-capstone-reviewer)

## Methodology and technical decisions

- Validate typed, explicitly synthetic evidence records and provenance states before generating a report.
- Use exact-identifier retrieval and structured review tools; unknown evidence causes abstention instead of invented scores.
- Keep recorded validation, historical references and artifact-association limits separate. Hash the canonical report to check deterministic output.
- Test provenance labels, missing-evidence refusal, injected identifiers, deterministic hashes, invalid metadata and non-finite scores.
- An optional ADK/Gemini agent explains tool evidence; the structured tool report remains authoritative. No trained model or prediction dataset is involved.

## Results and provenance

No historical scored submission or competition achievement is claimed for this entry. This is a new portfolio proposal.

## Reproduce

```sh
# From the repository root, with Python 3.11 and the QA dependencies installed:
python tools/test_helpers.py
```

This executes both offline agent notebooks, excludes package installation, uses synthetic fixtures and makes no provider calls. Alternatively, open this notebook in Jupyter and run the code cells in order; leave both installation and live-model flags disabled.

**Inputs:** None. All included numerical records are clearly fictional test fixtures, not competition results.

**Controls and resources:** Keep `ALLOW_LIVE_MODEL=False`. The default workflow uses standard-library modules and needs no API key. `requirements.txt` pins the optional ADK environment for Linux/Python 3.11; live provider behavior remains unverified. Enable it only after configuring your own key and available model.

**Generated artifacts:** `portfolio_outputs/capstone/{report.json,evaluation.json}` These remain ignored local outputs; do not commit data, predictions, weights or credentials.

`requirements.in` records direct dependencies; `requirements.txt` is an exact transitive Linux/Python 3.11 metadata resolution. This is not a certified Windows/CUDA environment or proof of a successful full model run. The notebook should use a fresh kernel after dependency changes.

## Skills demonstrated

Structured provenance, typed validation, evidence retrieval, deterministic workflows, regression testing and bounded agent orchestration.

## Evaluation limits

No official submission, video, judged score, award or deployment exists for this edition. A real judged entry requires the event-specific write-up/media deliverables. Tool tests do not certify model-generated prose, and artifact equality alone does not prove historical execution lineage.

See [quality checks](../../docs/QUALITY_REVIEW.md) for actual static/offline checks. Validation design, fixture tests and historical results must not be substituted for new achieved leaderboard performance.

## Publication and attribution

Individually reviewed for source-only public sharing on December 6, 2026; an accepted public Kaggle portfolio copy is linked above. Data, checkpoints and original prediction files are excluded. The GitHub edition may contain later documentation and validation fixes; the Kaggle copy is a prior snapshot, not proof of byte-identical execution. Follow competition rules and third-party licenses when obtaining assets. See [attribution](../../ATTRIBUTION.md).
