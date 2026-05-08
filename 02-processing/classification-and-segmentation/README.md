# Classification and segmentation

Mapping pixels (or regions) to discrete classes — land cover, crop type, building presence, damage class, etc.

## Three eras of techniques

### 1. Pixel-based classical ML — still the workhorse for many tasks

| Technique | Notes |
|---|---|
| **Random Forest** | Default — handles mixed features, robust to scale, interpretable. Use scikit-learn or Earth Engine `ee.Classifier.smileRandomForest()`. |
| **Gradient boosted trees** (XGBoost, LightGBM) | Often slightly better than RF; harder to tune. |
| **SVM** | Historical baseline; rarely beats trees today. |
| **k-NN** | Cheap baseline. |

Inputs: per-pixel feature vectors (bands, indices, multi-temporal stats, ancillary).

### 2. Object-based image analysis (OBIA)

Segment the image first (SLIC, multi-resolution, watershed), then classify segments.

- [eCognition](https://geospatial.trimble.com/products/ecognition) — commercial reference.
- [`scikit-image`](https://scikit-image.org/) — Python segmentation primitives.
- Used heavily in 30 m Landsat-era for sub-pixel accuracy.

### 3. Deep learning — when you have labels and need spatial context

| Library | What |
|---|---|
| [TorchGeo](torchgeo.md) | PyTorch + geospatial datasets + pretrained model zoo (ResNet, UNet, ViT) |
| [Raster Vision](raster-vision.md) | Higher-level pipeline framework for chip-based DL |
| [segment-geospatial](segment-geospatial-sam.md) | Segment Anything (SAM) on geospatial — interactive + automatic |
| [segmentation-models-pytorch](https://github.com/qubvel/segmentation_models.pytorch) | UNet variants and many encoders |
| [`mmsegmentation`](https://mmsegmentation.readthedocs.io/) | OpenMMLab segmentation framework |
| TensorFlow Keras | Equivalent stack for TF users |

## Pretrained foundation models for EO

| Model | What |
|---|---|
| **Prithvi (NASA + IBM)** | ViT pretrained on HLS for fine-tuning |
| **SatMAE** | Masked autoencoder pretrained on satellite imagery |
| **SAM (Segment Anything)** | Generic segmentation, works on satellite via [segment-geospatial](segment-geospatial-sam.md) |
| **Clay** | Multi-modal foundation model for EO (Clay Foundation) |
| **DOFA** | Cross-sensor foundation model |

## When to use what

- **Have labels + tabular features + 100s of training points:** Random Forest in Earth Engine or scikit-learn. *Default for crop-type classification, land cover update, etc.*
- **Have pixel-precise polygon labels for objects (buildings, fields, roads):** UNet / segformer via TorchGeo or segmentation-models-pytorch.
- **Have very few labels but want to extract objects:** SAM via segment-geospatial.
- **Need to extract structured information (counts, polygons):** OBIA pipeline (segment → attribute → classify).
- **Need to benchmark new methods:** TorchGeo's dataset + pretrained model zoo.

## Practical sequence

1. Define the class taxonomy clearly. *Wrong classes are the most common failure mode, not wrong models.*
2. Collect labels — interpret reference imagery yourself or use an existing labeled dataset (BigEarthNet, EuroSAT, Sen12MS, CloudSEN12, AGB datasets).
3. Choose a feature stack — bands, indices, multi-temporal stats, DEM, distance-to-roads.
4. Train and evaluate with a *spatial* train/test split (random splits leak in spatial data).
5. Apply at scale — chunked rioxarray + dask, or push the trained model to Earth Engine via `ee.Classifier`.

## Common pitfalls

- **Random train/test split leaks spatial autocorrelation.** Use blocked / leave-region-out CV.
- **Class imbalance** — rare classes need stratified sampling or class-balanced loss.
- **Boundary pixels are mixed.** Don't expect 99% per-pixel accuracy on 30 m grid.
- **Domain shift.** A model trained on Bavarian crops will fail on Brazilian crops without retraining.
- **Validation is harder than training** — get serious about reference data quality before tuning hyperparameters.

## See also

- [`../../03-insights/agriculture/`](../../03-insights/agriculture/)
- [`../../03-insights/urban/building-footprints.md`](../../03-insights/urban/building-footprints.md)
- [`../../03-insights/forestry/deforestation-monitoring.md`](../../03-insights/forestry/deforestation-monitoring.md)
