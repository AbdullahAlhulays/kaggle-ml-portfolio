# Shemagh detection and placement

Detect faces and shemaghs and classify whether the garment is correctly placed. The task combines localization with spatial reasoning rather than treating placement as an image-only label.

**Implementation: Reconstructed from earlier work.** Prepared with coding assistance on December 6, 2026. This portfolio edition is not presented as original historical submission source. Training and competition-data inference have not been executed for this edition.

[Notebook](notebooks/solution.ipynb) · [Competition](https://www.kaggle.com/competitions/dal-shemagh-detection-challenge) · [Rules](https://www.kaggle.com/competitions/dal-shemagh-detection-challenge/rules) · [Kaggle copy](https://www.kaggle.com/code/abdullahhalees/portfolio-shemagh-detection)

## Methodology and technical decisions

- Inspect placement imbalance and SHA-256 image duplicates; use one fold of `StratifiedGroupKFold(5)` so exact image duplicates cannot cross the split.
- Build a YOLO-format working dataset and oversample only the training partition. Validate normalized bounding-box annotations before fitting.
- Train YOLO11s from its architecture with no external detector weights. Defaults: 60 epochs, 640-pixel inputs, early-stopping patience 12.
- Extract face/garment confidence, normalized geometry, overlap and relative vertical position. Fit standardized, class-balanced logistic regression for placement.
- Report held-out detection mAP50–95 and placement F1 separately. The displayed 50/50 combination is a development estimate, not a verified replica of Kaggle scoring. Placement uses augmented inference.

## Results and provenance

Historical submission `50385779`: private **0.665**, public **0.709**. These are verified account submission records, not measurements from this reconstructed source. The exact original execution/version association is not established. Account position snapshot: 52/146 (December 4, 2026); it is not independently tied to this upload or reconstruction. No medal or award is claimed.

## Reproduce

```sh
python3.11 -m venv .venv
# Activate the environment for your shell, then:
python -m pip install -r competitions/dal-shemagh-detection-challenge/requirements.txt
python -m pip install jupyterlab
jupyter lab competitions/dal-shemagh-detection-challenge/notebooks/solution.ipynb
```

Before opening the notebook, set `COMPETITION_DATA_DIR` to your authorized extracted data directory. If unset, the notebook attempts `kagglehub.competition_download` using your own Kaggle access. Run setup and EDA first, review the training settings, then deliberately execute fitting and inference. The inline install cell is optional when requirements were already installed.

**Inputs:** `train_labels.csv`, `images/train/`, `images/test/` and `labels/train/` with YOLO text annotations. The code checks the assumed Face=0/Shemagh=1 label contract; confirm it against your release.

**Controls and resources:** `SEED`, `EPOCHS`, `IMAGE_SIZE` and `RUN_NAME` are explicit. Use a new `RUN_NAME` for every run: an existing export directory is deliberately not deleted. Detector training is GPU-intensive; no training was performed during this review.

**Generated artifacts:** `portfolio_outputs/shemagh/`, including isolated YOLO data, detector run artifacts, `submission.csv` and `validation.json`. These remain ignored local outputs; do not commit data, predictions, weights or credentials.

`requirements.in` records direct dependencies; `requirements.txt` is an exact transitive Linux/Python 3.11 metadata resolution. This is not a certified Windows/CUDA environment or proof of a successful full model run. The notebook should use a fresh kernel after dependency changes.

## Skills demonstrated

Object detection, annotation contracts, group-aware validation, imbalance handling, geometric features, test-time augmentation and two-stage ML pipelines.

## Evaluation limits

The held-out set also drives detector early stopping, so its metrics are development estimates. Geometry training uses fitted-detector predictions rather than cross-fitted detections, which may introduce distribution shift. Exact duplicates are grouped; perceptual near-duplicates and person-level identity overlap are not established as excluded. A separate untouched holdout would be needed for a stronger generalization claim.

See [quality checks](../../docs/QUALITY_REVIEW.md) for actual static/offline checks. Validation design, fixture tests and historical results must not be substituted for new achieved leaderboard performance.

## Publication and attribution

Individually reviewed for source-only public sharing on December 6, 2026; an accepted public Kaggle portfolio copy is linked above. Data, checkpoints and original prediction files are excluded. The GitHub edition may contain later documentation and validation fixes; the Kaggle copy is a prior snapshot, not proof of byte-identical execution. Follow competition rules and third-party licenses when obtaining assets. See [attribution](../../ATTRIBUTION.md).
