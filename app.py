"""CardioSense dashboard starter app."""

import json
from pathlib import Path

from flask import Flask, jsonify, render_template
from services.analytic import get_dashboard_analytics

app = Flask(__name__)
METRICS_DIR = Path(__file__).resolve().parent / "metrics"


def read_model_metrics(filename):
    """Load valid normalized classification metrics from a JSON file."""
    try:
        with (METRICS_DIR / filename).open(encoding="utf-8") as metrics_file:
            payload = json.load(metrics_file)
            model_metrics = {
                key: float(payload[key])
                for key in ("accuracy", "precision", "recall", "f1_score")
            }
    except (OSError, ValueError, TypeError, KeyError, json.JSONDecodeError):
        return None

    if any(not 0 <= value <= 1 for value in model_metrics.values()):
        return None
    return model_metrics


def format_accuracy(model_metrics):
    """Format accuracy for display in a summary card."""
    if model_metrics is None:
        return "Not available"
    return f"{model_metrics['accuracy']:.2%}"


@app.get("/")
def home():
    analytics = get_dashboard_analytics()
    random_forest_metrics = read_model_metrics("random_forest_metrics.json")
    fuzzy_metrics = read_model_metrics("fuzzy_metrics.json")
    metrics = [
        {"label": "Total records", "value": f"{analytics['total_records']:,}", "note": "Dataset loaded", "tone": "indigo", "icon": "fa-solid fa-database"},
        {"label": "Total model", "value": "2", "note": "Model types in this project", "tone": "teal", "icon": "fa-solid fa-layer-group"},
        {"label": "Random Forest", "value": format_accuracy(random_forest_metrics), "note": "Accuracy", "tone": "amber", "icon": "fa-solid fa-tree"},
        {"label": "Fuzzy", "value": format_accuracy(fuzzy_metrics), "note": "Accuracy", "tone": "indigo", "icon": "fa-solid fa-brain"},
        {"label": "Logistic Regression", "value": "Coming soon", "note": "Example card · metrics pending", "tone": "teal", "icon": "fa-solid fa-chart-line"},
        {"label": "Perceptron", "value": "Coming soon", "note": "Example card · metrics pending", "tone": "amber", "icon": "fa-solid fa-circle-nodes"},
    ]
    model_comparison = None
    if random_forest_metrics is not None and fuzzy_metrics is not None:
        comparison_keys = ("accuracy", "precision", "recall", "f1_score")
        model_comparison = {
            "categories": ["Accuracy", "Precision", "Recall", "F1 score"],
            "random_forest": [random_forest_metrics[key] * 100 for key in comparison_keys],
            "fuzzy": [fuzzy_metrics[key] * 100 for key in comparison_keys],
        }

    return render_template(
        "dashboard.html",
        metrics=metrics,
        quality=analytics["quality"],
        class_distribution=analytics["class_distribution"],
        model_comparison=model_comparison,
    )


@app.get("/fuzzy")
def fuzzy():
    """Render fuzzy classifier metrics and evaluation data."""
    try:
        with (METRICS_DIR / "fuzzy_metrics.json").open(encoding="utf-8") as metrics_file:
            fuzzy_metrics = json.load(metrics_file)
    except (OSError, ValueError, TypeError):
        fuzzy_metrics = None

    return render_template("fuzzy.html", fuzzy_metrics=fuzzy_metrics)


@app.get("/health")
def health():
    return jsonify(status="ok")


if __name__ == "__main__":
    app.run(debug=True)
