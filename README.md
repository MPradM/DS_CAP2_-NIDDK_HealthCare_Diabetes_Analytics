[![How it works](https://www.gitskins.com/api/badge/diagram?repo=MPradM/DS_CAP2_-NIDDK_HealthCare_Diabetes_Analytics)](https://www.gitskins.com/MPradM/DS_CAP2_-NIDDK_HealthCare_Diabetes_Analytics)

# DS_CAP2_NIDDK_HealthCare_Diabetes_Analytics

DS_CAP2: End-to-end data science capstone combining Python clinical EDA, feature engineering, ML/DL modeling, calibration, explainability, and subgroup fairness auditing (Notebooks 1–5) with Tableau Public dashboards (`DB1`–`DB3`) and a guided story (`NIDDK_Diabetes_Analytics_Overview`). NIDDK clinical healthcare & diabetes risk analytics modeling on `diabetes.csv`. Includes leakage-free preprocessing, zero-as-missing imputation, stratified CV, KNN/ML/DL comparison, ROC/AUC & sensitivity-calibrated classification evaluation, and Tableau BI reporting under CRISP-DM and TDSP standards.

- **Repository:** https://github.com/MPradM/DS_CAP2_-NIDDK_HealthCare_Diabetes_Analytics.git
- **Dataset:** `data/raw/diabetes.csv` (768 rows × 9 columns; 500 non-diabetic, 268 diabetic)
- **Workflow:** CRISP-DM + Microsoft TDSP with ISRIS step documentation and JSON handoff anchors (`data/interim/`)

## Repository Structure
- `notebooks/` — End-to-end pipeline:
  - `01_data_audit_missingness_schema.ipynb`
  - `02_clinical_eda_and_risk_profiling.ipynb`
  - `03_feature_engineering_and_imputation.ipynb`
  - `04_classification_ml_dl_models.ipynb`
  - `05_calibration_explainability_fairness.ipynb`
- `src/` — Reusable Python helpers (`io_utils.py`, `features.py`, `modeling.py`, `export_tableau.py`).
- `data/` — `raw/` (`diabetes.csv`, `Healthcare_PR.DOCX`/`.pdf`), `interim/` (`01`–`05_handoff_anchor.json`), `processed/`, and `TableauWD_imports/`.
- `models/` — Persisted champion model artifact (`04_champion_model.joblib`).
- `outputs/` — `figures/`, `tables/`, `reports/`, and `TableauWD_exports/` (`dashboards/`, `images/`, `stories/`, `workbooks/`).

## Key Artifacts & Findings
- **Population & Risk Cohort (`diabetes_full_clean_nb5.csv`, n = 768):** 500 Non-Diabetic (65.1%) vs. 268 Diabetic (34.9%). Prevalence peaks in the `50–55` (71.4%) and `40–45` (56.8%) age brackets, with diabetic counts rising sharply above the 126 mg/dL fasting glucose threshold.
- **Clinical Correlations (`02_correlation_matrix_train_masked.csv`, train n = 614):** Top linear correlates with `Outcome` are `Glucose` (r = 0.52), `Insulin` (r = 0.35), and `BMI` (r = 0.33), alongside multicollinearity between `BMI`–`SkinThickness` (r = 0.64) and `Glucose`–`Insulin` (r = 0.61).
- **Model Drivers (`05_permutation_feature_importance.csv`, test n = 154):** RandomForest permutation feature importance (30 repeats) confirms `Glucose` (0.0755), `BMI` (0.0435), and `Age` (0.0284) as the top ROC-AUC drivers.
- **Subgroup Fairness Audit (`05_subgroup_fairness_audit.csv`, threshold = 0.550):** At Youden's J threshold, sensitivity is strong for `Obese I` (0.818) and `Obese II+` (0.864) but lower for `Overweight` (0.400) and ages `25–30` (0.462), while specificity dips in ages `50–55` (0.333).
- **Tableau Deliverables (`outputs/TableauWD_exports/`):** Organized into `dashboards/` (`DB1`–`DB3`), `images/` (`V1`–`V7`), `stories/` (`S1`–`S3`), and `workbooks/` (`DS_CAP2_NIDDK_Healthcare_Diabetes_Analytics.twbx`).

## TableauWD_exports Notes
- Static story captures (`stories/S1`–`S3`) reflect the dashboard frames at export time; for full interactivity, tooltips, and drill-downs, open `workbooks/DS_CAP2_NIDDK_Healthcare_Diabetes_Analytics.twbx`.

## Setup
```bash
python -m venv .venv
.venv\Scripts\activate  # Windows
pip install -r requirements.txt

```
Author
Pradipta M. (MPradM)
