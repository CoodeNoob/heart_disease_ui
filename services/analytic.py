"""Load the heart dataset and calculate dashboard summary values."""

from pathlib import Path

import pandas as pd


DATA_PATH = Path(__file__).resolve().parents[1] / "data_source" / "heart.csv"


def get_dashboard_analytics(csv_path: str | Path = DATA_PATH) -> dict:
    """Return record-quality counts and target-class counts for the dashboard."""
    data = pd.read_csv(csv_path)
    raw_records = len(data)
    unique_records = len(data.drop_duplicates())

    class_distribution = []
    if "target" in data.columns:
        counts = data["target"].dropna().value_counts().sort_index()
        target_labels = {0: "No disease", 1: "Disease"}
        class_distribution = [
            {
                "name": target_labels.get(label, f"Class {label}"),
                "value": int(count),
            }
            for label, count in counts.items()
        ]

    return {
        "quality": [
            {"label": "Raw records", "value": f"{raw_records:,}"},
            {"label": "Unique records", "value": f"{unique_records:,}"},
            {"label": "Duplicates", "value": f"{raw_records - unique_records:,}"},
            {"label": "Missing values", "value": f"{int(data.isna().sum().sum()):,}"},
        ],
        "class_distribution": class_distribution,
        "total_records": raw_records,
    }
