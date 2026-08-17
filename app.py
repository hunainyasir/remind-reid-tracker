"""
REMIND Tracker - Flask Web Application
Deployable on PythonAnywhere and similar PaaS platforms.

Serves:
  - Project landing page (index.html)
  - Documentation / method page
  - API health endpoint
"""
import os
import sys
from pathlib import Path
from flask import Flask, send_from_directory, jsonify, render_template_string

REPO_ROOT = Path(__file__).resolve().parent

app = Flask(__name__, static_folder=str(REPO_ROOT))

INDEX_HTML = (REPO_ROOT / "index.html").read_text(encoding="utf-8")
METHOD_HTML_PATH = REPO_ROOT / "REMIND_METHOD.md"


@app.route("/")
def index():
    return send_from_directory(str(REPO_ROOT), "index.html")


@app.route("/health")
def health():
    return jsonify({
        "status": "ok",
        "project": "REMIND",
        "version": "1.0.0",
        "description": "RE-Identification with Memory for INDoor Navigation",
    })


@app.route("/api/info")
def api_info():
    return jsonify({
        "project": "REMIND - RE-Identification with Memory for INDoor Navigation",
        "authors": [
            "Pablo Diaz-Pereda",
            "Alejandro Rodriguez-Ramos",
            "David Perez-Saura",
            "Pascual Campoy",
        ],
        "affiliation": "Computer Vision and Aerial Robotics Group (CVAR-UPM), Universidad Politecnica de Madrid",
        "paper": "https://arxiv.org/abs/2607.09267",
        "code": "https://github.com/cvar-vision-dl/remind-reid-tracker",
        "features": [
            "DINOv3 patch feature extraction",
            "Multi-prototype appearance memory",
            "Part-level and background descriptors",
            "Neighbor context reasoning",
            "Hungarian assignment with ambiguity safeguards",
            "Known-set distance disambiguation",
        ],
        "detector_backends": ["YOLO instance segmentation", "DAVIS ground-truth masks"],
        "dino_models": ["ViT-S", "ViT-B", "ViT-L", "ViT-7B"],
    })


@app.route("/static/<path:filename>")
def serve_static(filename):
    return send_from_directory(str(REPO_ROOT), filename)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    debug = os.environ.get("FLASK_DEBUG", "0") == "1"
    app.run(host="0.0.0.0", port=port, debug=debug)
