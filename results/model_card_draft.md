# Model card (draft): pest hint model, 2026-12-31
Intended use: a preliminary hint that helps an officer sort pest reports and shows which pest to check for. It is not a diagnosis. An officer reviews every case. When confidence is below 0.8 the model answers "unsure, refer to officer".
Classes: bemisia_argentifolii, helicoverpa_armigera, myzus_persicae, spodoptera_exigua, spodoptera_litura, tetranychus_urticae, thrips_palmi, zeugodacus_cucurbitae
Training data: fill in dataset names, links and licences. 3040 train, 601 validation and 598 test images after near-duplicate grouping (perceptual hash, <= 8 bits, including rotations and flips).
Base model: mobilenet_v3_small (torchvision, ImageNet-1k pretrained). Weights licence: not listed by torchvision: read the recipe link above and the torchvision docs, then write the licence of the weights (and the ImageNet terms) in docs/COMPONENTS.md

## Results
- Public locked test: accuracy 0.7709 (n=598). Always guessing the commonest class: 0.2007. Untrained head: 0.1237.
- Missed pests on the public test: not tracked (no NO_PEST class).
- With the unsure rule (threshold 0.8): answers 0.737 of photos, 0.902 correct when it answers.
- "Should say unsure" set: said unsure on not run of not run photos.
- Robustness on public test photos (accuracy): blur 0.597, dark 0.744, glare 0.716, centre crop 0.784, low resolution 0.6.
- Local photos, public-trained model: accuracy not run (n=not run, not run plants). Always guessing the commonest class: not run.
- Held-out local plants, before retraining not run, after not run.
- Forgetting check, public test accuracy: not run before and not run after local retraining.

## Known limits
- Public photos are lab or web style. Accuracy on local photos is expected to be lower and is reported above.
- Near-duplicate grouping does not catch heavy crops or colour changes, so the public score may still be optimistic.
- The local test set is small. Quote counts, not only percentages.
- The confidence threshold was fitted on public validation photos, not local ones.
- Only the listed pests are covered. Other pests and beneficial insects should give "unsure", but this is tested only on the small unsure set.
- Fill in: whether any public photos carry credit text or watermarks, and how that was handled.
