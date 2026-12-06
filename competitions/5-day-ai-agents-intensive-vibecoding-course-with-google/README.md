# Agents course: safe tools and session memory

Expose small, testable tools to an assistant while keeping arithmetic execution and session history bounded. This is an agent engineering learning demo, not a trained ML model or competition achievement.

**Implementation: New proposed solution.** Prepared with coding assistance on December 6, 2026. This portfolio edition is not presented as original historical submission source. Offline deterministic workflows were executed successfully; optional live models were not called.

[Notebook](notebooks/solution.ipynb) · [Competition](https://www.kaggle.com/competitions/5-day-ai-agents-intensive-vibecoding-course-with-google) · [Rules](https://www.kaggle.com/competitions/5-day-ai-agents-intensive-vibecoding-course-with-google/rules) · [Kaggle copy](https://www.kaggle.com/code/abdullahhalees/portfolio-agents-course-tools)

## Methodology and technical decisions

- Use synthetic requests and a small authored note lookup; no competition dataset, feature engineering or model training is required.
- Parse arithmetic with Python AST and allow only bounded numeric constants, unary signs and four arithmetic operators; never execute arbitrary user Python.
- Route requests through a deterministic controller with a per-session deque capped at eight turns.
- Test arithmetic correctness, code-injection/exponentiation rejection, division-by-zero handling, unknown topics and independent session histories.
- An optional Google ADK/Gemini adapter exposes the same narrow tools. Its behavior is separate from the tested deterministic controller.

## Results and provenance

No historical scored submission or competition achievement is claimed for this entry. This is a new portfolio proposal.

## Reproduce

```sh
# From the repository root, with Python 3.11 and the QA dependencies installed:
python tools/test_helpers.py
```

This executes both offline agent notebooks, excludes package installation, uses synthetic fixtures and makes no provider calls. Alternatively, open this notebook in Jupyter and run the code cells in order; leave both installation and live-model flags disabled.

**Inputs:** None. Fixtures are synthetic, and session memory is ephemeral.

**Controls and resources:** Keep `ALLOW_LIVE_MODEL=False` for the default offline path. The notebook runs its core with Python standard-library modules. `requirements.txt` pins the optional ADK environment for Linux/Python 3.11; it is not necessary for offline tool tests. Live use requires separately configured `GOOGLE_API_KEY`, an available `GEMINI_MODEL` and deliberate opt-in.

**Generated artifacts:** `portfolio_outputs/course_agent/{evaluation.json,inference_example.json}` These remain ignored local outputs; do not commit data, predictions, weights or credentials.

`requirements.in` records direct dependencies; `requirements.txt` is an exact transitive Linux/Python 3.11 metadata resolution. This is not a certified Windows/CUDA environment or proof of a successful full model run. The notebook should use a fresh kernel after dependency changes.

## Skills demonstrated

Tool contracts, AST validation, bounded state, refusal behavior, deterministic testing and an optional model-agent integration.

## Evaluation limits

No course completion, certificate, leaderboard score, production deployment or live-model reliability is claimed. Passing fixed adversarial fixtures is not proof of general LLM safety. The optional provider path was not called.

See [quality checks](../../docs/QUALITY_REVIEW.md) for actual static/offline checks. Validation design, fixture tests and historical results must not be substituted for new achieved leaderboard performance.

## Publication and attribution

Individually reviewed for source-only public sharing on December 6, 2026; an accepted public Kaggle portfolio copy is linked above. Data, checkpoints and original prediction files are excluded. The GitHub edition may contain later documentation and validation fixes; the Kaggle copy is a prior snapshot, not proof of byte-identical execution. Follow competition rules and third-party licenses when obtaining assets. See [attribution](../../ATTRIBUTION.md).
