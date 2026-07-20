# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [2.0.0] - 2026-07-20

### Added
- `requirements.txt` and `requirements-dev.txt` for dependency management.
- `pyproject.toml` with project metadata and tool configurations (black, mypy, flake8, pytest).
- `CODE_OF_CONDUCT.md` (Contributor Covenant v2.1).
- `CODEOWNERS` file for default PR reviewers.
- `.editorconfig` for cross-editor formatting consistency.
- `.gitattributes` for line ending normalization and binary markers.
- `.github/dependabot.yml` for automated dependency updates.
- `.github/workflows/release.yml` for tagged release workflow.
- `__init__.py` files for `metrics/`, `missing_value/`, and `tests/` packages.
- `docs/architecture.md` — system architecture with Mermaid diagrams.
- `docs/dataset.md` — full dataset documentation with UCI attribution.
- Backward-compatibility aliases for renamed classes.

### Changed
- **BREAKING**: Renamed `roc_auc` class → `ROCAUCMetric` (PEP 8 compliance).
- **BREAKING**: Renamed `Categorical_Imputer` class → `CategoricalImputer` (PEP 8 compliance).
- Extracted inline column lists to module-level constants (`NUMERICAL_COLUMNS`, `ALL_COLUMN_NAMES`).
- Extracted magic numbers to named constants (`TEST_SIZE`, `RANDOM_STATE`).
- Replaced hardcoded Matplotlib backend with `Agg` for headless compatibility.
- Enhanced CI workflow: Python version matrix (3.10–3.12), flake8 linting, black formatting check, pip-audit security scan.
- Rewrote `README.md` with badges, architecture diagram, full API docs, roadmap, and dataset attribution.
- Updated `SECURITY.md` to recommend GitHub private vulnerability reporting.
- Updated `CONTRIBUTING.md` with Code of Conduct reference and dev setup instructions.
- Expanded `.gitignore` with comprehensive Python/LaTeX/IDE patterns.
- Reorganized test suite into focused test classes.
- Added comprehensive docstrings to all modules, classes, and functions.
- Moved Jupyter notebooks to `notebooks/` directory.
- Moved LaTeX research paper to `docs/paper/`.

### Removed
- Deleted LaTeX build artifacts (`notebook.aux`, `.log`, `.out`, `.synctex.gz`).
- Deleted loose Jupyter output PNGs from root (`output_*.png`).
- Removed committed `__pycache__/` directories.
- Removed unused variable `thresholds` from `roc_curve()` call.

## [1.0.0] - 2026-07-20

### Added
- Added `run_pipeline.py` script as a command-line interface (CLI) to execute the complete machine learning workflow.
- Created `tests/test_pipeline.py` containing automated unit tests for preprocessing, table reporting, plotting, and training.
- Created standard community documentation files: `README.md`, `LICENSE`, `SECURITY.md`, `CONTRIBUTING.md`, and issue/pull request templates.
- Configured GitHub Actions CI workflow to run tests automatically.

### Changed
- Refactored `missing_value/fill_missing_values.py` to use Scikit-Learn's native `SimpleImputer` instead of the deprecated `sklearn_pandas.CategoricalImputer`.
- Modernized `metrics/roc_auc.py` with type hinting and added support for non-interactive plot exporting.
- Modernized `missing_value/missing_values_table.py` with type hinting and clean print statements.
