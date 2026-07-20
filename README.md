<p align="center">
  <h1 align="center">🩺 Chronic Kidney Disease Detection</h1>
  <p align="center">
    End-to-end Machine Learning pipeline for predicting Chronic Kidney Disease using XGBoost
    <br />
    <a href="docs/architecture.md"><strong>Architecture »</strong></a>
    ·
    <a href="docs/dataset.md"><strong>Dataset »</strong></a>
    ·
    <a href="#quick-start"><strong>Quick Start »</strong></a>
  </p>
</p>

<p align="center">
  <a href="https://github.com/R27riyaSharma/Kideny-Disease-0.1/actions/workflows/ci.yml">
    <img src="https://github.com/R27riyaSharma/Kideny-Disease-0.1/actions/workflows/ci.yml/badge.svg" alt="CI">
  </a>
  <a href="LICENSE">
    <img src="https://img.shields.io/badge/license-MIT-blue.svg" alt="License: MIT">
  </a>
  <img src="https://img.shields.io/badge/python-3.10%20|%203.11%20|%203.12-blue.svg" alt="Python">
  <img src="https://img.shields.io/badge/code%20style-black-000000.svg" alt="Code Style: Black">
</p>

---

## Overview

A **production-grade, fully-tested** machine learning pipeline that predicts Chronic Kidney Disease (CKD) from clinical and blood test indicators. Built on the [UCI CKD Dataset](https://archive.ics.uci.edu/dataset/336/chronic+kidney+disease) (400 patients, 24 features), the pipeline handles missing data, trains an XGBoost classifier, and produces evaluation metrics automatically.

### Key Features

- 🔬 **Automated Preprocessing** — Handles missing values (`?` sentinels) via median/most-frequent imputation + one-hot encoding using scikit-learn `ColumnTransformer`
- 🚀 **XGBoost Classification** — Gradient-boosted decision tree model achieving high AUC on test data
- 📊 **Automated Evaluation** — Generates ROC curves and AUC scores automatically
- ✅ **Fully Tested** — Comprehensive test suite with 7 test cases covering all modules
- 🔄 **CI/CD** — GitHub Actions with lint, format, test matrix (Python 3.10–3.12), and security audit
- 📦 **Modern Python** — `pyproject.toml`, type hints, PEP 8 compliance, and `requirements.txt`

---

## Architecture

```mermaid
flowchart LR
    A["📄 CSV Dataset<br/>400 × 25"] --> B["🔧 Preprocessing<br/>Clean + Impute"]
    B --> C["✂️ Train/Test Split<br/>70% / 30%"]
    C --> D["🤖 XGBoost<br/>Classifier"]
    D --> E["📊 ROC AUC<br/>Evaluation"]
    E --> F["💾 Metrics<br/>PNG + Score"]
```

> Full architecture documentation: [docs/architecture.md](docs/architecture.md)

---

## Technology Stack

| Category | Technology |
|----------|-----------|
| Language | Python 3.10+ |
| Data | Pandas, NumPy |
| Machine Learning | Scikit-Learn, XGBoost |
| Visualization | Matplotlib |
| Testing | pytest |
| Linting | flake8, black, mypy |
| CI/CD | GitHub Actions |
| Security | pip-audit, Dependabot |

---

## Project Structure

```text
├── .github/
│   ├── ISSUE_TEMPLATE/
│   │   ├── bug_report.md           # Bug report template
│   │   └── feature_request.md      # Feature request template
│   ├── workflows/
│   │   ├── ci.yml                  # CI: lint + format + test + security
│   │   └── release.yml             # Release workflow on version tags
│   ├── dependabot.yml              # Automated dependency updates
│   └── PULL_REQUEST_TEMPLATE.md    # PR template
├── datasets/
│   ├── chronic_kidney_disease.csv  # UCI CKD dataset (400 rows)
│   ├── chronic_kidney_disease.info.txt  # Dataset metadata
│   └── columns.txt                 # Column name reference
├── docs/
│   ├── architecture.md             # System architecture & data flow
│   ├── dataset.md                  # Dataset documentation & attribution
│   └── paper/                      # LaTeX research paper
├── metrics/
│   ├── __init__.py                 # Package exports
│   └── roc_auc.py                  # ROCAUCMetric class
├── missing_value/
│   ├── __init__.py                 # Package exports
│   ├── fill_missing_values.py      # CategoricalImputer class
│   └── missing_values_table.py     # Missing values diagnostic
├── notebooks/
│   ├── Kidney Disease Study.ipynb          # Exploratory analysis
│   └── Kidney Disease Study-Best.ipynb     # Best model notebook
├── tests/
│   ├── __init__.py                 # Test package
│   └── test_pipeline.py            # Unit test suite (7 tests)
├── .editorconfig                   # Cross-editor formatting
├── .gitattributes                  # Line ending normalization
├── .gitignore                      # Git ignore rules
├── CHANGELOG.md                    # Version history
├── CODE_OF_CONDUCT.md              # Contributor Covenant v2.1
├── CODEOWNERS                      # Default code reviewers
├── CONTRIBUTING.md                 # Contribution guidelines
├── LICENSE                         # MIT License
├── README.md                       # This file
├── SECURITY.md                     # Security policy
├── pyproject.toml                  # Project metadata & tool config
├── requirements.txt                # Runtime dependencies
├── requirements-dev.txt            # Development dependencies
└── run_pipeline.py                 # CLI pipeline entrypoint
```

---

## Quick Start

### Prerequisites

- Python 3.10 or higher
- pip

### Installation

```bash
# Clone the repository
git clone https://github.com/R27riyaSharma/Kideny-Disease-0.1.git
cd kidney-disease-detection

# Create and activate a virtual environment
python -m venv venv
source venv/bin/activate        # Linux / macOS
venv\Scripts\activate           # Windows

# Install dependencies
pip install -r requirements.txt

# (Optional) Install development dependencies
pip install -r requirements-dev.txt
```

### Running the Pipeline

```bash
# Run with defaults (dataset: datasets/chronic_kidney_disease.csv)
python run_pipeline.py

# Custom dataset and output directory
python run_pipeline.py --data path/to/data.csv --output_dir results
```

**CLI Arguments**:

| Flag | Default | Description |
|------|---------|-------------|
| `--data` | `datasets/chronic_kidney_disease.csv` | Path to dataset CSV |
| `--output_dir` | `metrics` | Directory for output plots |

### Running Tests

```bash
# Using pytest (recommended)
python -m pytest tests/ -v

# Or using unittest directly
python -m unittest discover tests/
```

---

## Development

### Code Quality Commands

```bash
# Format code
black --line-length 100 .

# Lint
flake8 . --max-line-length=100 --extend-ignore=E203,W503

# Type check
mypy run_pipeline.py --ignore-missing-imports

# Security audit
pip-audit --strict
```

### Building

This project does not require a build step. To install it as a package:

```bash
pip install -e .
```

---

## API Overview

### `run_pipeline.py`
| Function | Description |
|----------|-------------|
| `load_and_preprocess_data(filepath)` | Load CSV, replace `?` with NaN, encode target |
| `build_pipeline(num_cols, cate_cols)` | Build ColumnTransformer + XGBoost pipeline |
| `main()` | CLI entrypoint — orchestrates full workflow |

### `metrics.roc_auc`
| Class | Methods | Description |
|-------|---------|-------------|
| `ROCAUCMetric` | `.auc()`, `.plot_roc(save_path)` | AUC computation and ROC curve plotting |

### `missing_value.fill_missing_values`
| Class | Methods | Description |
|-------|---------|-------------|
| `CategoricalImputer` | `.fit_transform(df)` | DataFrame-preserving categorical imputation |

### `missing_value.missing_values_table`
| Function | Description |
|----------|-------------|
| `missing_values_table(df)` | Generate missing-value diagnostic report |

---

## Performance & Security

### Performance
- **Efficient preprocessing** via scikit-learn `ColumnTransformer` — single-pass imputation and encoding
- **XGBoost** — optimized gradient boosting with histogram-based tree learning
- **Non-interactive plotting** — Matplotlib `Agg` backend for headless/CI execution

### Security
- **No secrets in code** — no hardcoded credentials or API keys
- **Dependency auditing** — automated via `pip-audit` in CI
- **Dependabot** — automatic dependency update PRs
- **Least-privilege CI** — GitHub Actions use `contents: read` permissions
- **Input validation** — `FileNotFoundError` raised for missing datasets

---

## Configuration

| Setting | Location | Purpose |
|---------|----------|---------|
| `RANDOM_STATE = 21` | `run_pipeline.py` | Reproducibility seed |
| `TEST_SIZE = 0.3` | `run_pipeline.py` | Train/test split ratio |
| XGBoost params | `build_pipeline()` | `max_depth=3, lr=0.1, n_estimators=100` |
| Tool configs | `pyproject.toml` | black, mypy, flake8, pytest settings |

---

## Roadmap

- [ ] Add cross-validation and hyperparameter tuning (GridSearchCV / Optuna)
- [ ] Add model persistence (joblib / pickle export)
- [ ] Add confusion matrix, precision/recall/F1 to evaluation
- [ ] Add a REST API wrapper (FastAPI) for model serving
- [ ] Add Docker containerization for reproducible environments
- [ ] Add feature importance visualization
- [ ] Expand test coverage with edge cases and integration tests

---

## Known Limitations

- **Small dataset** — 400 samples may not generalize to broader populations
- **No feature engineering** — raw features used as-is without domain-specific transformations
- **Single model** — only XGBoost is trained; no model comparison or ensemble
- **No model persistence** — model must be retrained on each execution
- **Class imbalance** — 62.5% CKD / 37.5% not-CKD, not explicitly addressed

---

## Contributing

Contributions are welcome! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/amazing-feature`
3. Commit changes: `git commit -m 'feat: add amazing feature'`
4. Push to branch: `git push origin feature/amazing-feature`
5. Open a Pull Request

---

## License

Distributed under the **MIT License**. See [LICENSE](LICENSE) for details.

---

## Author

**Riya Kumari** — [GitHub](https://github.com/R27riyaSharma)

---

## Dataset Attribution

This project uses the **Chronic Kidney Disease** dataset from the [UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/336/chronic+kidney+disease), collected by Dr. P. Soundarapandian (Apollo Hospitals) and L. Jerlin Rubini (Alagappa University).

See [docs/dataset.md](docs/dataset.md) for full documentation.
