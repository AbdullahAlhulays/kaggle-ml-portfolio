# Cell instance segmentation

Separate individual cells in microscopy images. Instance masks support cell counting and morphology analysis; pixel accuracy alone cannot establish whether touching cells were separated correctly.

**Implementation: New proposed solution.** Prepared with coding assistance on December 6, 2026. This portfolio edition is not presented as original historical submission source. Training and competition-data inference have not been executed for this edition.

[Notebook](notebooks/solution.ipynb) · [Competition](https://www.kaggle.com/competitions/sartorius-cell-instance-segmentation) · [Rules](https://www.kaggle.com/competitions/sartorius-cell-instance-segmentation/rules) · [Kaggle copy](https://www.kaggle.com/code/abdullahhalees/portfolio-sartorius-cell-segmentation)

## Methodology and technical decisions

- Inspect per-image instance counts and split whole images 80/20, stratifying by cell type when feasible. Cells from the same image cannot cross the split.
- Decode column-major run-length masks, discard degenerate boxes, normalize each image using its own 1st/99th percentiles, and apply joint horizontal flips to images, boxes and masks.
- Replace the Mask R-CNN classification/mask heads with background/cell heads. Defaults: 12 epochs, batch size 2, AdamW at `2e-4`, gradient clipping at 5.
- Evaluate instance precision `TP / (TP + FP + FN)` averaged over IoU thresholds 0.50–0.95. Fixed confidence/mask thresholds and score-ordered overlap removal are part of the inference contract.

## Results and provenance

No historical scored submission or competition achievement is claimed for this entry. This is a new portfolio proposal.

## Reproduce

```sh
python3.11 -m venv .venv
# Activate the environment for your shell, then:
python -m pip install -r competitions/sartorius-cell-instance-segmentation/requirements.txt
python -m pip install jupyterlab
jupyter lab competitions/sartorius-cell-instance-segmentation/notebooks/solution.ipynb
```

Before opening the notebook, set `COMPETITION_DATA_DIR` to your authorized extracted data directory. If unset, the notebook attempts `kagglehub.competition_download` using your own Kaggle access. Run setup and EDA first, review the training settings, then deliberately execute fitting and inference. The inline install cell is optional when requirements were already installed.

**Inputs:** `train.csv`, `sample_submission.csv`, `train/<id>.png` and `test/<id>.png` from the authorized release.

**Controls and resources:** `EPOCHS`, `BATCH`, `SCORE_THRESHOLD`, `MASK_THRESHOLD` and `USE_PRETRAINED` are explicit. Standard COCO weights download only if `USE_PRETRAINED=True`; set it false for architecture-only initialization. Training can require substantial GPU resources.

**Generated artifacts:** `portfolio_outputs/sartorius/{submission.csv,model.pt,validation.json}` These remain ignored local outputs; do not commit data, predictions, weights or credentials.

`requirements.in` records direct dependencies; `requirements.txt` is an exact transitive Linux/Python 3.11 metadata resolution. This is not a certified Windows/CUDA environment or proof of a successful full model run. The notebook should use a fresh kernel after dependency changes.

## Skills demonstrated

PyTorch/torchvision detection APIs, instance segmentation, mask encodings, image augmentation, sparse overlap computation and validation design.

## Evaluation limits

The model used for inference fits the training partition only. There is no full-data refit, official submission, award or verified leaderboard result. The fixed local metric is not COCO AP. Image-level isolation does not establish patient-level generalization when patient metadata is unavailable.

See [quality checks](../../docs/QUALITY_REVIEW.md) for actual static/offline checks. Validation design, fixture tests and historical results must not be substituted for new achieved leaderboard performance.

## Publication and attribution

Individually reviewed for source-only public sharing on December 6, 2026; an accepted public Kaggle portfolio copy is linked above. Data, checkpoints and original prediction files are excluded. The GitHub edition may contain later documentation and validation fixes; the Kaggle copy is a prior snapshot, not proof of byte-identical execution. Follow competition rules and third-party licenses when obtaining assets. See [attribution](../../ATTRIBUTION.md).
