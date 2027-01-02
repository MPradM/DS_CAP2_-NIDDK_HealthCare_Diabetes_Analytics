"""Verification and manifest helpers for outputs/TableauWD_exports."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Iterable

DEFAULT_EXPECTED_EXPORTS: tuple[str, ...] = (
    "dashboards/DB1_Cohort_&_Risk_Overview.png",
    "dashboards/DB2_Clinical_Drivers_&_Correlations.png",
    "dashboards/DB3_Model_Drivers_&_Fairness.png",
    "images/V1. outcome_population_pie.png",
    "images/V2. glucose_bmi_scatter.png",
    "images/V3. diagnostic_histograms.png",
    "images/V4. correlation_heatmap.png",
    "images/V5. age_bracket_bubble.png",
    "images/V6. model_drivers_feature_importance.png",
    "images/V7. subgroup_fairness_audit.png",
    "stories/S1_NIDDK_Diabetes_Analytics_Overview.png",
    "stories/S2_NIDDK_Diabetes_Analytics_Overview.png",
    "stories/S3_NIDDK_Diabetes_Analytics_Overview.png",
    "workbooks/DS_CAP2_NIDDK_Healthcare_Diabetes_Analytics.twbx",
)


def verify_tableau_exports(
    exports_dir: str | Path,
    expected_files: Iterable[str] = DEFAULT_EXPECTED_EXPORTS,
) -> dict[str, list[str]]:
    """Check which expected Tableau export files exist under outputs/TableauWD_exports."""
    base = Path(exports_dir)
    present: list[str] = []
    missing: list[str] = []

    for rel_path in expected_files:
        if (base / rel_path).exists():
            present.append(rel_path)
        else:
            missing.append(rel_path)

    return {"present": present, "missing": missing}


def write_export_manifest(
    exports_dir: str | Path,
    manifest_path: str | Path,
    workbook_name: str = "DS_CAP2_NIDDK_Healthcare_Diabetes_Analytics.twbx",
    story_name: str = "NIDDK_Diabetes_Analytics_Overview",
) -> Path:
    """Write a lightweight inventory JSON of files currently in TableauWD_exports."""
    base = Path(exports_dir)
    files = (
        sorted(str(p.relative_to(base)).replace("\\", "/") for p in base.rglob("*") if p.is_file())
        if base.exists()
        else []
    )
    payload = {
        "workbook": workbook_name,
        "story": story_name,
        "exports_dir": str(base),
        "file_count": len(files),
        "files": files,
    }
    out = Path(manifest_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return out