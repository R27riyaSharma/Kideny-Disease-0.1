# Architecture Overview

## System Architecture

This project implements a **batch ML classification pipeline** — a supervised learning system that trains on labeled clinical data and produces a binary prediction (CKD vs. not-CKD).

```mermaid
flowchart LR
    A["CSV Dataset"] --> B["load_and_preprocess_data()"]
    B --> C["Missing Values Report"]
    B --> D["Train / Test Split"]
    D --> E["build_pipeline()"]
    E --> F["ColumnTransformer\n(Impute + Encode)"]
    F --> G["XGBClassifier"]
    G --> H["Predictions"]
    H --> I["ROCAUCMetric"]
    I --> J["AUC Score + ROC Plot"]
```

## Component Breakdown

### 1. Data Layer (`datasets/`)
- **Source**: UCI Machine Learning Repository — *Early Stage of Indians Chronic Kidney Disease*
- **Format**: 400 rows × 25 columns (header-less CSV, `?` as missing sentinel)
- **Split**: 250 CKD, 150 not-CKD (62.5% / 37.5%)

### 2. Preprocessing Layer (`missing_value/`)
| Module | Class/Function | Responsibility |
|--------|---------------|----------------|
| `fill_missing_values.py` | `CategoricalImputer` | Wraps `SimpleImputer` preserving DataFrame structure |
| `missing_values_table.py` | `missing_values_table()` | Diagnostic report of missing values per column |

### 3. Pipeline Layer (`run_pipeline.py`)
- **Numerical features** (14 cols): Median imputation via `SimpleImputer`
- **Categorical features** (10 cols): Most-frequent imputation → One-Hot Encoding via `ColumnTransformer`
- **Model**: `XGBClassifier` (max_depth=3, lr=0.1, 100 estimators)
- **Split**: 70% train / 30% test, stratified

### 4. Evaluation Layer (`metrics/`)
| Module | Class | Responsibility |
|--------|-------|----------------|
| `roc_auc.py` | `ROCAUCMetric` | Computes AUC score and generates ROC curve plots |

### 5. Testing Layer (`tests/`)
- 5 test classes covering all components
- Uses `tempfile` for isolation — no test artifacts persist

### 6. CI/CD Layer (`.github/workflows/`)
| Workflow | Trigger | Jobs |
|----------|---------|------|
| `ci.yml` | Push/PR to main | Lint, format check, test matrix (3.10–3.12), security audit |
| `release.yml` | Version tags | Test + GitHub Release |

## Technology Stack

| Category | Technology | Version |
|----------|-----------|---------|
| Language | Python | ≥ 3.10 |
| Data | Pandas, NumPy | ≥ 2.0, ≥ 1.24 |
| ML | Scikit-Learn, XGBoost | ≥ 1.3, ≥ 1.7 |
| Visualization | Matplotlib | ≥ 3.7 |
| Testing | pytest | ≥ 7.0 |
| CI/CD | GitHub Actions | — |
| Linting | flake8, black, mypy | — |

## Data Flow

```mermaid
sequenceDiagram
    participant User
    participant CLI as run_pipeline.py
    participant Data as load_and_preprocess_data()
    participant Pipe as build_pipeline()
    participant Eval as ROCAUCMetric

    User->>CLI: python run_pipeline.py --data path
    CLI->>Data: Load CSV, replace "?", encode target
    Data-->>CLI: DataFrame, num_cols, cate_cols
    CLI->>CLI: Print missing values report
    CLI->>CLI: Train/test split (70/30, stratified)
    CLI->>Pipe: Build ColumnTransformer + XGBoost
    Pipe-->>CLI: Fitted pipeline
    CLI->>Eval: Compute AUC, plot ROC
    Eval-->>CLI: AUC score, saved PNG
    CLI-->>User: Console output + metrics/roc_auc_curve.png
```
