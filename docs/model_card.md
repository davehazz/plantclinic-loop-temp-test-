# Model card: pest visual classification model

## Intended use

A preliminary hint that helps an extension officer sort tomato pest reports and shows which pest to check for. It suggests the top three of eight pests with a confidence score, and answers "unsure, refer to officer" when confidence is below 0.80 (provisional, to be set with the officer). It is not a diagnosis. An officer reviews every case.

Not intended for: diagnosing a crop on its own; choosing or advising on pesticides without an officer; identifying pests outside the eight classes; judging crops other than tomato; being the only evidence in a decision that affects a farmer's crop.

## Model

* Classes: bemisia\_argentifolii (silverleaf whitefly), helicoverpa\_armigera, myzus\_persicae (green peach aphid), spodoptera\_exigua, spodoptera\_litura, tetranychus\_urticae (two-spotted spider mite), thrips\_palmi, zeugodacus\_cucurbitae (melon fly).  
* MobileNetV3-small (torchvision) with ImageNet-1k pretrained weights, fine-tuned in two stages (output layer, then last four blocks). Input 224 x 224\. Seed 42\.  
* Weights licence: \[FILL IN after checking the torchvision recipe link and the ImageNet terms; also record it in THIRD\_PARTY\_DEPENDENCIES\_AND\_LICENCES\].

&nbsp;

## Training data

* Database of eight common tomato pest images (Huang and Chuang, Mendeley Data, DOI 10.17632/s62zm6djd2.1). Licence: CC BY 4.0 (as stated on the Mendeley Data page). Attribution: Huang, M.-L. and Chuang, T. C., "A database of eight common tomato pest images", Mendeley Data, V1, 2020, DOI 10.17632/s62zm6djd2.1.  
* 4,263 images, 4,239 used after near-duplicate grouping (perceptual hash, 8 bits or fewer of 64, including rotations and flips). Split by group and class: 3,040 train, 601 validation, 598 test. The test set was fixed before training.

&nbsp;

## Results (public test set, 598 photos)

* Top-1 accuracy 77.1% (461 of 598). Top-3 accuracy 94.6% (566 of 598).  
* Always guessing the commonest class: 20.1%. Untrained output layer: 12.4%.  
* Weakest class: spodoptera\_exigua, 43 of 83 correct, mostly confused with spodoptera\_litura. Counting either Spodoptera label as correct for either species, 163 of 181 photos (90%) are right.  
* With the unsure rule at 0.80: answers 73.7% of photos, 90.2% of those correct (43 wrong answers).  
* Photos that should give "unsure": Not tested.  
* Accuracy on altered test photos: blur 59.7%, darkness 74.4%, glare 71.6%, centre crop 78.4%, low resolution 60.0%.  
* Not tested on local photos.

&nbsp;

## Known limits

* Training and test photos are public lab or web images. Accuracy on local phone photos was not measured and is expected to be lower.  
* Grouping found 1,129 groups for 609 original photos, so some crops may sit on both sides of a split and the public score is optimistic.  
* Small test classes (thrips\_palmi 15 photos, zeugodacus\_cucurbitae 39): quote counts, not only percentages.  
* Spodoptera exigua and S. litura are often swapped. Even experts find them hard to separate from a photo.  
* The confidence threshold was fitted on public validation photos and is provisional.  
* Only eight pests are covered. Other pests and beneficial insects should give "unsure", \[tested only on a small unsure set / not yet tested\].  
* The model classifies the whole image. It does not find where the pest is.  
* Some training photos show credit text or image IDs in a corner. This was not removed.  
* Next step: collect officer-labelled local photos and test again.
