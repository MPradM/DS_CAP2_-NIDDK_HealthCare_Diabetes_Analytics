"""Model loading, threshold evaluation, and subgroup fairness helpers."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import joblib
import numpy as np
import pandas as pd
from sklearn.metrics import confusion_matrix, roc_auc_score


def load_champion_model(model_path: str | Path) -> Any:
    """Load the persisted champion model artifact (04_champion_model.joblib)."""
    path = Path(model_path)
    if not path.exists():
        raise FileNotFoundError(f"Champion model not found: {path}")
    return joblib.load(path)


def evaluate_binary_threshold(
    y_true: np.ndarray,
    y_prob: np.ndarray,
    threshold: float = 0.550,
) -> dict[str, float | int]:
    """Compute ROC-AUC, Sensitivity, Specificity, and confusion counts at threshold."""
    y_pred = (y_prob >= threshold).astype(int)
    tn, fp, fn, tp = confusion_matrix(y_true, y_pred, labels=[0, 1]).ravel()
    sensitivity = float(tp / (tp + fn)) if (tp + fn) > 0 else float("nan")
    specificity = float(tn / (tn + fp)) if (tn + fp) > 0 else float("nan")
    roc_auc = float(roc_auc_score(y_true, y_prob)) if len(np.unique(y_true)) == 2 else float("nan")

    return {
        "n": int(len(y_true)),
        "threshold": float(threshold),
        "roc_auc": roc_auc,
        "sensitivity": sensitivity,
        "specificity": specificity,
        "tp": int(tp),
        "fp": int(fp),
        "tn": int(tn),
        "fn": int(fn),
    }


def load_fairness_audit(csv_path: str | Path) -> pd.DataFrame:
    """Read the subgroup fairness audit table exported by Notebook 5."""
    path = Path(csv_path)
    if not path.exists():
        raise FileNotFoundError(f"Fairness audit CSV not found: {path}")
    return pd.read_csv(path)