# Madinah crowd-count reconstruction

Estimate missing and future camera crowd counts under different observation boundaries. Separating retrospective reconstruction from forecasting matters because future observations can make an apparently accurate forecast invalid.

**Implementation: Reconstructed from earlier work.** Prepared with coding assistance on December 6, 2026. This portfolio edition is not presented as original historical submission source. Training and competition-data inference have not been executed for this edition.

[Notebook](notebooks/solution.ipynb) · [Competition](https://www.kaggle.com/competitions/MDA-Ethical-AI-KAUST-Academy) · [Rules](https://www.kaggle.com/competitions/MDA-Ethical-AI-KAUST-Academy/rules) · [Kaggle copy](https://www.kaggle.com/code/abdullahhalees/portfolio-madinah-crowd-counts)

## Methodology and technical decisions

- Inspect available counts by task kind and camera. Keep whole days separate during development evaluation.
- Construct cyclic time features, forecast horizons, camera priors, last-observed values/ages, donor-camera summaries and interpolation references.
- Fit priors outside the queried recording. Hide the target camera or missing window before feature construction; cut off every camera at `now` for forecast/hidden-future queries.
- Fit median-imputed Extra Trees (300 trees) and LightGBM (350 estimators, learning rate 0.035); blend predictions 50/50 using a choice fixed before validation.
- Report task-wise MAE relative to the notebook's fallback references. This synthetic masking protocol is a development diagnostic, not the organizer's exact hidden generator or official normalization.

## Results and provenance

Historical submission `58638447`: private **0.856**, public **0.843**. These are verified account submission records, not measurements from this reconstructed source. The exact original execution/version association is not established. The recorded public/private mean is **0.8495**, lower is better, under the competition’s final-ranking rule. Account position snapshot: 362/456 (December 4, 2026); it is not independently tied to this upload or reconstruction. No medal or award is claimed.

## Reproduce

```sh
python3.11 -m venv .venv
# Activate the environment for your shell, then:
python -m pip install -r competitions/mda-ethical-ai-kaust-academy/requirements.txt
python -m pip install jupyterlab
jupyter lab competitions/mda-ethical-ai-kaust-academy/notebooks/solution.ipynb
```

Before opening the notebook, set `COMPETITION_DATA_DIR` to your authorized extracted data directory. If unset, the notebook attempts `kagglehub.competition_download` using your own Kaggle access. Run setup and EDA first, review the training settings, then deliberately execute fitting and inference. The inline install cell is optional when requirements were already installed.

**Inputs:** Authorized `train.csv`, `test.csv` and `sample_submission.csv`; released observations remain distinct from unobserved target rows. The notebook validates required keys, uniqueness and prediction-to-sample alignment.

**Controls and resources:** `SEED`, `KINDS`, the gap simulation and `model_pair()` define the experiment. This is a CPU tree pipeline; leave-day-out fitting still repeats model fits and may take time. No private kernel output or checkpoint bundle is required.

**Generated artifacts:** `portfolio_outputs/madinah/{submission.csv,validation.json}` These remain ignored local outputs; do not commit data, predictions, weights or credentials.

`requirements.in` records direct dependencies; `requirements.txt` is an exact transitive Linux/Python 3.11 metadata resolution. This is not a certified Windows/CUDA environment or proof of a successful full model run. The notebook should use a fresh kernel after dependency changes.

## Skills demonstrated

Temporal feature engineering, information-boundary design, tree ensembles, causal masking, missing-data reconstruction and leave-day-out evaluation.

## Evaluation limits

No independent reconstruction score is available. Synthetic windows and normalized development ratios do not reproduce the official test generator. Matching a historical upload does not prove this source version produced it. Future-label perturbation, hidden-camera masking and missing-window masking have offline regression checks.

See [quality checks](../../docs/QUALITY_REVIEW.md) for actual static/offline checks. Validation design, fixture tests and historical results must not be substituted for new achieved leaderboard performance.

## Publication and attribution

Individually reviewed for source-only public sharing on December 6, 2026; an accepted public Kaggle portfolio copy is linked above. Data, checkpoints and original prediction files are excluded. The GitHub edition may contain later documentation and validation fixes; the Kaggle copy is a prior snapshot, not proof of byte-identical execution. Follow competition rules and third-party licenses when obtaining assets. See [attribution](../../ATTRIBUTION.md).
