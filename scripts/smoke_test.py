"""Checks the photo model service without the browser.
Usage:  python scripts/smoke_test.py path/to/insect_photo.jpg [another.jpg ...]
Needs only the Python standard library. Start the service first: python server/app.py
"""
import json, sys, urllib.request, uuid

BASE = "http://127.0.0.1:8000"

def get(path):
    with urllib.request.urlopen(BASE + path, timeout=10) as r:
        return json.load(r)

def post_image(path):
    boundary = uuid.uuid4().hex
    data = open(path, "rb").read()
    body = (f"--{boundary}\r\nContent-Disposition: form-data; name=\"image\"; filename=\"photo.jpg\"\r\n"
            f"Content-Type: application/octet-stream\r\n\r\n").encode() + data + f"\r\n--{boundary}--\r\n".encode()
    req = urllib.request.Request(BASE + "/predict", data=body,
        headers={"Content-Type": f"multipart/form-data; boundary={boundary}"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)

try:
    h = get("/health")
except Exception as e:
    sys.exit(f"FAIL: service not reachable ({e}). Run: python server/app.py")
print("health:", h)
if not h.get("weights_found"):
    sys.exit("FAIL: weights not found. Put pest_hint_final.pt in server/model/")
if len(sys.argv) < 2:
    sys.exit("Health OK. Now give me a photo: python scripts/smoke_test.py photo.jpg")
for p in sys.argv[1:]:
    r = post_image(p)
    print(f"\n{p}\n  answer: {r['answer']}")
    for t in r["top3"]:
        print(f"  {t['confidence']:.0%}  {t['name']}")
print("\nPASS: the model service answers.")
