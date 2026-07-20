# Dataset Documentation

## Source

**Title**: Early Stage of Indians Chronic Kidney Disease (CKD)

**Origin**: UCI Machine Learning Repository

**Collected by**:
- **Dr. P. Soundarapandian, M.D., D.M.** — Senior Consultant Nephrologist, Apollo Hospitals, Karaikudi, Tamil Nadu, India
- **L. Jerlin Rubini** — Research Scholar, Alagappa University
- **Dr. P. Eswaran** — Assistant Professor, Department of CSE, Alagappa University

**Date**: July 2015

---

## Dataset Characteristics

| Property | Value |
|----------|-------|
| Instances | 400 |
| Features | 24 (11 numeric, 13 nominal) |
| Target | `class` — binary (ckd / notckd) |
| Class Distribution | 250 CKD (62.5%), 150 not-CKD (37.5%) |
| Missing Values | Yes — encoded as `?` |

---

## Feature Descriptions

### Numerical Features

| Column | Full Name | Unit | Range |
|--------|-----------|------|-------|
| `age` | Age | years | — |
| `bp` | Blood Pressure | mm/Hg | — |
| `bgr` | Blood Glucose Random | mg/dL | — |
| `bu` | Blood Urea | mg/dL | — |
| `sc` | Serum Creatinine | mg/dL | — |
| `sod` | Sodium | mEq/L | — |
| `pot` | Potassium | mEq/L | — |
| `hemo` | Hemoglobin | g% | — |
| `pcv` | Packed Cell Volume | — | — |
| `wc` | White Blood Cell Count | cells/cumm | — |
| `rc` | Red Blood Cell Count | millions/cmm | — |

### Nominal Features (treated as numerical)

| Column | Full Name | Values |
|--------|-----------|--------|
| `sg` | Specific Gravity | 1.005, 1.010, 1.015, 1.020, 1.025 |
| `al` | Albumin | 0, 1, 2, 3, 4, 5 |
| `su` | Sugar | 0, 1, 2, 3, 4, 5 |

### Categorical Features

| Column | Full Name | Values |
|--------|-----------|--------|
| `rbc` | Red Blood Cells | normal, abnormal |
| `pc` | Pus Cell | normal, abnormal |
| `pcc` | Pus Cell Clumps | present, notpresent |
| `ba` | Bacteria | present, notpresent |
| `htn` | Hypertension | yes, no |
| `dm` | Diabetes Mellitus | yes, no |
| `cad` | Coronary Artery Disease | yes, no |
| `appet` | Appetite | good, poor |
| `pe` | Pedal Edema | yes, no |
| `ane` | Anemia | yes, no |

### Target Variable

| Column | Full Name | Values |
|--------|-----------|--------|
| `class` | Diagnosis | ckd (Chronic Kidney Disease), notckd (Not CKD) |

---

## Preprocessing Applied

1. **Sentinel replacement**: `"?"` → `NaN`
2. **Numeric coercion**: All numerical columns cast to `float64`
3. **Target encoding**: `ckd` → `1`, `notckd` → `0`
4. **Imputation** (inside pipeline):
   - Numerical: Median imputation
   - Categorical: Most-frequent imputation → One-Hot Encoding

---

## Citation

If using this dataset, please cite:

> Rubini, L.J., Soundarapandian, P., & Eswaran, P. (2015). Chronic Kidney Disease. UCI Machine Learning Repository.
