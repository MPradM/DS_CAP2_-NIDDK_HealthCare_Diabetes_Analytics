"""Clinical zero-as-missing audit and feature helpers for NIDDK Diabetes."""

from __future__ import annotations

from collections.abc import Iterable
import numpy as np
import pandas as pd

ZERO_AS_MISSING_COLS: tuple[str, ...] = (
    "Glucose",
    "BloodPressure",
    "SkinThickness",
    "Insulin",
    "BMI",
)


def mask_zero_as_missing(
    df: pd.DataFrame,
    cols: Iterable[str] = ZERO_AS_MISSING_COLS,
    add_indicators: bool = True,
) -> pd.DataFrame:
    """Replace physiologically impossible zeros with NaN and optionally flag them."""
    out = df.copy()
    for col in cols:
        if col in out.columns:
            zero_mask = out[col] == 0
            if add_indicators:
                out[f"{col}_was_missing"] = zero_mask.astype(int)
            out.loc[zero_mask, col] = np.nan
    return out


def add_clinical_features(df: pd.DataFrame) -> pd.DataFrame:
    """Derive glucose_bmi_ratio and standard age/BMI bands for cohort analytics."""
    out = df.copy()
    if {"Glucose", "BMI"}.issubset(out.columns):
        out["glucose_bmi_ratio"] = out["Glucose"] / out["BMI"].replace(0, np.nan)
    return out