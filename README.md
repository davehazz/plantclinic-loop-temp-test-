# Plant Clinic Closed Loop: Insect Pest Identification

Team Tree Musketeers with Two Branches, GROW-TT track, AIIC Open-Source AI Hackathon 2026-27.
Licence: code Apache 2.0, documents CC BY 4.0.

A farmer photographs an insect and describes it. A small photo model gives an officer a **hint**
(top 3 guesses, or "unsure, refer to officer"). The officer confirms or corrects it, and the farmer
sees the reviewed answer. Consented, reviewed records are the basis for later model improvement.

## What is real and what is simulated
| Part | Status |
|---|---|
| Farmer and officer screens, priority, offline queue, trends | Working browser prototype. Data is held in browser memory and is lost on refresh. |
| Photo model hint | **Real but experimental.** MobileNetV3-small, 8 classes, runs on CPU through `server/app.py`. Not part of the page itself; if the service is off, the page shows only the illustrative result. |
| Officer logins, database, real sync, model retraining | Not built. Described in `ARCHITECTURE.md`. |

Sample case records are synthetic. A human officer reviews every result.

## Run it (about 5 minutes)
You need Node 18+ and, for the photo hint, Python 3.10+.

**1. The page**
```
npm ci
npm run dev          # open http://127.0.0.1:5173
```
Without the model it still runs the full demo. `npm run build:standalone` makes a single
`Plant_Clinic_Closed_Loop.html` that opens by double-click.

**2. The photo hint (optional)**
```
python -m venv .venv
.venv\Scripts\activate          # Windows;  on Mac/Linux: source .venv/bin/activate
pip install -r server/requirements.txt
```
Put `pest_hint_final.pt` in `server/model/` (the weights are not in this repository; ask the team
for the file). Then:
```
python server/app.py            # http://127.0.0.1:8000/health should say weights_found: true
```
In the page, choose **Check an insect**, upload a photo, pick a description, then **Identify and send**.
The case screen shows a "Photo model hint" box. No GPU is needed.

## Model evidence
See `results/` and `docs/COMPONENTS.md`. On a locked public test set (598 images, near-duplicates grouped):
accuracy 0.771 (always guessing the commonest class: 0.201); with the 0.8 "unsure" rule it answers
73.7% of photos and is right 90.2% of the time when it answers. Accuracy falls to about 0.60 on blurred or
low-resolution photos. **Not yet measured:** local farm photos and non-target insects. Public photos
are lab or web style, so field accuracy is expected to be lower.

## Layout
`main.jsx`, `styles.css`: the page. `server/`: photo hint service. `notebooks/`: training notebook.
`results/`: logs, results table, model card draft. `ARCHITECTURE.md`, `THIRD_PARTY_DEPENDENCIES_AND_LICENCES.md`, `docs/COMPONENTS.md`.
