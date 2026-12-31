"""Plant Clinic photo-hint service (experimental).

Runs a small CPU model (MobileNetV3-small, 8 insect classes) on one photo and
returns the top 3 guesses or "unsure, refer to officer".  It is a hint for an
officer, never a diagnosis.  The weights file is NOT in the repository:
put pest_hint_final.pt in server/model/ (see README).
"""
import io, json, os
from pathlib import Path
from flask import Flask, jsonify, request

HERE = Path(__file__).parent
META = json.loads((HERE / "model" / "pest_hint_meta.json").read_text())
WEIGHTS = Path(os.environ.get("PEST_MODEL_PATH", HERE / "model" / "pest_hint_final.pt"))
CLASSES, TEMP, TAU = META["classes"], META["temperature"], META["threshold"]

# Plain-language names for the officer screen (scientific name stays visible).
COMMON = {
    "bemisia_argentifolii": "Silverleaf whitefly",
    "helicoverpa_armigera": "Cotton bollworm / tomato fruitworm",
    "myzus_persicae": "Green peach aphid",
    "spodoptera_exigua": "Beet armyworm",
    "spodoptera_litura": "Tobacco cutworm",
    "tetranychus_urticae": "Two-spotted spider mite (a mite, not an insect)",
    "thrips_palmi": "Melon thrips",
    "zeugodacus_cucurbitae": "Melon fly",
}

app = Flask(__name__)
_model = None


@app.after_request
def cors(resp):  # the page is served from another local port or from a file
    resp.headers["Access-Control-Allow-Origin"] = "*"
    resp.headers["Access-Control-Allow-Headers"] = "Content-Type"
    return resp


def load():
    global _model
    if _model is None:
        import torch
        from torchvision import models
        m = models.mobilenet_v3_small(weights=None)
        m.classifier[3] = torch.nn.Linear(m.classifier[3].in_features, len(CLASSES))
        m.load_state_dict(torch.load(WEIGHTS, map_location="cpu"))
        _model = m.eval()
    return _model


def preprocess(img):
    from torchvision import transforms as T  # same as the notebook's eval transform
    tfm = T.Compose([T.Resize(256), T.CenterCrop(META["img_size"]), T.ToTensor(),
                     T.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225])])
    return tfm(img.convert("RGB")).unsqueeze(0)


@app.get("/health")
def health():
    return jsonify(ok=True, weights_found=WEIGHTS.exists(), classes=len(CLASSES), threshold=TAU)


@app.post("/predict")
def predict():
    if "image" not in request.files:
        return jsonify(error="send the photo as form field 'image'"), 400
    if not WEIGHTS.exists():
        return jsonify(error=f"weights not found at {WEIGHTS}"), 503
    from PIL import Image
    import torch
    try:
        img = Image.open(io.BytesIO(request.files["image"].read()))
    except Exception:
        return jsonify(error="could not read that image"), 400
    with torch.no_grad():
        probs = (load()(preprocess(img)) / TEMP).softmax(-1)[0]
    conf, idx = probs.topk(3)
    top3 = [{"class": CLASSES[i], "name": COMMON[CLASSES[i]], "confidence": round(c, 3)}
            for i, c in zip(idx.tolist(), conf.tolist())]
    unsure = top3[0]["confidence"] < TAU
    return jsonify(unsure=unsure, top3=top3, threshold=TAU,
                   answer="Unsure, refer to officer" if unsure else top3[0]["name"],
                   model="mobilenet_v3_small, 8 classes, trained 2026-12-31",
                   note="Preliminary hint only. An officer must confirm the identity and pest status.")


if __name__ == "__main__":
    print("weights found:", WEIGHTS.exists(), WEIGHTS)
    app.run(host="127.0.0.1", port=int(os.environ.get("PORT", 8000)))
