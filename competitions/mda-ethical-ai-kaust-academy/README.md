# Madinah crowd-count reconstruction

[Competition](https://www.kaggle.com/competitions/MDA-Ethical-AI-KAUST-Academy) · [Rules](https://www.kaggle.com/competitions/MDA-Ethical-AI-KAUST-Academy/rules) · [Notebook](notebooks/solution.ipynb)

## Implementation

**Reconstructed from earlier work.** Task-specific causal/retrospective masking, camera lags and donor features, leave-day-out validation, Extra Trees/LightGBM blend, interpolation reference and per-kind normalized MAE.

## Historical evidence

Historical private/public score: **0.856 / 0.843**, submission `58638447`. The competition selects by the public/private mean: **0.8495**, lower is better. The reconstructed/portfolio edition is unexecuted and makes no achieved-score claim. Account overview rank: 362/456. This position is not independently linked to the best historical upload.

## Run

Use Python 3.11, install `requirements.txt`, obtain the competition data under its rules and run the notebook in order. Its setup includes inline dependencies for the Kaggle copy. Mode flags in inherited pipelines distinguish validation/OOF/final training; full fits and model downloads are deliberate user actions. No private datasets or trained weights are distributed.

## Validation boundary

Notebook schema, Python syntax, embedded worker syntax and offline helper checks are verified separately in the main QA report. This is **not** an end-to-end training certification. Inspect generated validation output before making any accuracy claim.

## Provenance

New implementation; no historical authorship claimed.
Reconstruction and cleanup were performed with coding assistance on December 6, 2026. See the main README for historical metrics, publication links and remaining runtime limits.

## Dependency resolution

`requirements.in` preserves the declared direct dependencies; `requirements.txt` is an exact transitive resolution for Linux/Python 3.11, generated without installing training frameworks. A full training environment was not executed. The Kaggle copy includes the resolved packages inline.

## Publication review

Reviewed individually on December 6, 2026. The rules permit public code sharing, and the new portfolio notebook is publicly available on Kaggle through the normal accepted publication route. No private datasets or original prediction uploads are distributed. [Public Kaggle copy](https://www.kaggle.com/code/abdullahhalees/portfolio-madinah-crowd-counts).
