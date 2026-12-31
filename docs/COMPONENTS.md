# Components, data and licences (photo model)

| Component | Version | Licence | Source | Notes |
|---|---|---|---|---|
| PyTorch | see requirements | BSD-3-Clause | pytorch.org | Inference and training |
| torchvision | see requirements | BSD-3-Clause | github.com/pytorch/vision | Model code and transforms |
| Flask | >=3 | BSD-3-Clause | palletsprojects.com | Local service |
| Pillow | >=10 | MIT-CMU (HPND) | python-pillow.org | Image loading |
| MobileNetV3-small ImageNet1K_V1 weights | torchvision | **To confirm.** torchvision does not state a weights licence; the code is BSD-3-Clause and the weights come from training on ImageNet. | torchvision model zoo | Starting point for fine-tuning. Confirm before final submission. |
| Insect photo dataset (8 classes, 4,239 images) | | **TO FILL IN: dataset name, link, licence** | | Folders BA, HA, MP, SE, SL, TP, TU, ZC. Rule: CC BY, CC0 or similar only. If no licence is stated, say so here. |
| Trained weights `pest_hint_final.pt` (6 MB) | trained 2026-12-31 | Apache 2.0 for our training code. Weights inherit the terms of the data above. | Team | Not committed. Share by Drive link. |

Classes: Bemisia argentifolii, Helicoverpa armigera, Myzus persicae, Spodoptera exigua,
Spodoptera litura, Tetranychus urticae, Thrips palmi, Zeugodacus cucurbitae.
