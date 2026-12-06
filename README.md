# Kaggle Machine Learning Portfolio

Five complete public notebooks spanning computer vision, crowd-count forecasting/reconstruction and tool-using agents. Eight additional NLP, vision and tabular solutions are maintained privately because their competition publication controls restrict public notebooks. **There is one canonical notebook per entry across the two current collections: 5 public + 8 private = 13.**

[Kaggle profile](https://www.kaggle.com/abdullahhalees) · [Publication review](docs/PUBLICATION_REVIEW.md) · [Quality checks](docs/QUALITY_REVIEW.md)

## Start here

- **Temporal ML:** [Madinah](competitions/mda-ethical-ai-kaust-academy/README.md) explains information boundaries, donor features and day-held-out evaluation in a reconstructed pipeline.
- **Computer vision:** [cell instance segmentation](competitions/sartorius-cell-instance-segmentation/README.md) is a proposed Mask R-CNN solution with mask encodings and instance-level evaluation.
- **Runnable offline:** the [course tools](competitions/5-day-ai-agents-intensive-vibecoding-course-with-google/README.md) and [evidence reviewer](competitions/vibecoding-agents-capstone-project/README.md) execute with synthetic fixtures and no API calls. These are agent learning demos, not trained ML achievements.

## Public notebooks

Historical private/public scores are verified submission records, **not results achieved by reconstructed editions**. No notebook in this release was trained or submitted during preparation. Course/capstone proposals have no numerical leaderboard result.

| Entry | Models and ML techniques | Historical private / public | Account position snapshot* | Provenance |
| --- | --- | --- | --- | --- |
| [Cell instance segmentation](competitions/sartorius-cell-instance-segmentation/README.md) | Mask R-CNN, image-level stratified validation, microscopy contrast normalization, RLE masks, instance-level precision over IoU thresholds and overlap-safe inference. | No scored submission | Unranked | New proposed solution |
| [Shemagh detection and placement](competitions/dal-shemagh-detection-challenge/README.md) | YOLO detection trained from scratch, class imbalance handling, horizontal-flip inference and a supervised geometric placement classifier evaluated on held-out images. | 0.665 / 0.709 | 52 / 146 | Reconstructed from earlier work |
| [Agents course: safe tools and session memory](competitions/5-day-ai-agents-intensive-vibecoding-course-with-google/README.md) | Typed function tools, request routing, bounded session memory, input/output validation, adversarial tests and an optional Google ADK/Gemini adapter. | No scored submission | Unranked | New proposed solution |
| [Agents capstone: evidence-grounded experiment reviewer](competitions/vibecoding-agents-capstone-project/README.md) | Evidence retrieval, provenance-aware claims, a bounded tool workflow, abstention on missing evidence, regression evaluation and an optional Google ADK/Gemini adapter. | No scored submission | Unranked | New proposed solution |
| [Madinah crowd-count reconstruction](competitions/mda-ethical-ai-kaust-academy/README.md) | Task-specific causal/retrospective masking, camera lags and donor features, leave-day-out validation, Extra Trees/LightGBM blend, interpolation reference and per-kind normalized MAE. | 0.856 / 0.843 | 362 / 456 | Reconstructed from earlier work |

*Account positions were captured December 4, 2026. They are not proven ranks of the listed upload or reconstructed notebook. None of the five public notebooks is recovered original submission source: two are reconstructions and three are new proposals. No awards are claimed.

Madinah's selected historical result follows its actual final-ranking rule: minimize the mean of public/private components, **0.8495**. It is a reference target for the reconstructed notebook, not a reproduced result. Historical evidence was audited December 4, 2026; this publication review is dated December 6, 2026. Account/final rankings are not inferred from a best historical upload.

## Additional experience — restricted source

These are self-authored high-level descriptions of the portfolio work. They disclose no competition datasets, examples, schemas, detailed rules or private metrics. They do not claim organizer clearance for the source or reconstructed performance.

| Project area | Technologies and techniques | Source status |
| --- | --- | --- |
| Arabic punctuation restoration | AraBERT, target-only overlapping chunks, exact word/punctuation alignment, document-level folds, three-seed log-probability fusion and checkpoint selection. | Private code; organizer/platform clearance required |
| Game genre classification | Sparse text models and two DeBERTa-v3-small seeds, multi-label loss, per-label thresholds and validation-based per-label blending. | Private code; organizer/platform clearance required |
| Tajweed audio classification | Speaker-aware validation, multi-resolution log-mel spectrograms, generic ImageNet CNN encoders, class-aware loss and probability blending. | Private code; organizer/platform clearance required |
| Arabic medical inquiry routing | AraBERT/AraModernBERT fine-tuning, TF-IDF LinearSVC, normalized-text group isolation, validation-only ensemble/bias selection; direct train-memory label overrides removed. | Private code; organizer/platform clearance required |
| Sensor fault classification | Feature-triplet model search, tree ensembles, LightGBM/CatBoost, forward-time folds, threshold tuning, group postprocessing and out-of-fold stacking. | Private code; organizer/platform clearance required |
| Butterfly and moth classification | EfficientNet-V2-S, letterboxing and grayscale augmentation, AdamW, EMA, warm-up/cosine schedule, mixed precision, stratified folds, probability ensembling and TTA. | Private code; organizer/platform clearance required |
| Transaction categorization | Merchant/date/amount features, grouped out-of-fold CatBoost and sparse TF-IDF logistic models, probability alignment and validation-based blending; post-outcome timestamps excluded. | Private code; organizer/platform clearance required |
| Neuronal cell instance segmentation | ConvNeXt distance/flow instance segmentation, full-image inference, cell-centered training, EMA, flow clustering and validation-only postprocessing selection. | Private code; organizer/platform clearance required |

Restricted notebooks and detailed historical evidence remain in a separate private repository. They are not duplicated here. No private competition code is hidden in Git history, branches or downloadable artifacts of this new public repository.

## Reproduce and verify

Each public entry has a notebook, methodology README, direct dependency specification and exact Linux/Python 3.11 dependency lock. Obtain competition data and permitted pretrained weights separately. Read runtime and mode settings before deliberately starting training.

```sh
python -m pip install -r requirements-qa.txt
python tools/check_notebooks.py
python tools/test_helpers.py
```

Schema/syntax checks, dependency resolution and offline helper tests are not end-to-end training or leaderboard reproduction. No GPU jobs, original-notebook changes or prediction submissions were made. See ATTRIBUTION.md for recovered/reconstructed/new-work attribution and third-party boundaries.
