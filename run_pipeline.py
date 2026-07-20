#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Kidney Disease Detection Pipeline
===================================

End-to-end CLI pipeline that loads the UCI Chronic Kidney Disease dataset,
handles missing values, trains an XGBoost classifier, and evaluates
performance via ROC AUC.

Usage::

    python run_pipeline.py
    python run_pipeline.py --data datasets/chronic_kidney_disease.csv --output_dir metrics
"""

from __future__ import annotations

import argparse
import os

import numpy as np
import pandas as pd
import xgboost as xgb
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder

from metrics.roc_auc import ROCAUCMetric
from missing_value.missing_values_table import missing_values_table

# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------

#: Numerical feature columns in the CKD dataset.
NUMERICAL_COLUMNS: list[str] = [
    "age", "bp", "sg", "al", "su",
    "bgr", "bu", "sc", "sod", "pot",
    "hemo", "pcv", "wc", "rc",
]

#: All 25 column names in the CKD dataset (24 features + 1 target).
ALL_COLUMN_NAMES: list[str] = [
    "age", "bp", "sg", "al", "su",
    "rbc", "pc", "pcc", "ba",
    "bgr", "bu", "sc", "sod", "pot",
    "hemo", "pcv", "wc", "rc",
    "htn", "dm", "cad", "appet", "pe", "ane",
    "class",
]

#: Default path to the dataset CSV relative to the project root.
DEFAULT_DATA_PATH = "datasets/chronic_kidney_disease.csv"

#: Default output directory for metrics and plots.
DEFAULT_OUTPUT_DIR = "metrics"

#: Train/test split ratio.
TEST_SIZE = 0.3

#: Random seed for reproducibility.
RANDOM_STATE = 21


# ---------------------------------------------------------------------------
# Data loading
# ---------------------------------------------------------------------------

def load_and_preprocess_data(
    filepath: str,
) -> tuple[pd.DataFrame, list[str], list[str]]:
    """Load the CKD CSV and perform initial preprocessing.

    Steps performed:
    1. Read the header-less CSV with predefined column names.
    2. Replace the ``"?"`` sentinel with ``NaN``.
    3. Map the target column (``class``) to binary (1 = CKD, 0 = not CKD).
    4. Coerce numerical columns to proper numeric dtypes.

    Parameters
    ----------
    filepath : str
        Path to the dataset CSV file.

    Returns
    -------
    tuple[pd.DataFrame, list[str], list[str]]
        ``(df, num_cols, cate_cols)`` — the preprocessed DataFrame plus the
        lists of numerical and categorical column names.

    Raises
    ------
    FileNotFoundError
        If *filepath* does not exist.
    """
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"Dataset file not found at {filepath}")

    print(f"Loading dataset from {filepath}...")
    df = pd.read_csv(filepath, header=None, names=ALL_COLUMN_NAMES)

    # Replace sentinel missing-value marker
    df.replace("?", np.nan, inplace=True)

    # Binary target: 1 = CKD, 0 = not CKD
    df["class"] = (
        df["class"]
        .astype(str)
        .str.strip()
        .apply(lambda x: 1 if x.startswith("ckd") else 0)
    )

    # Derive categorical columns dynamically
    num_cols = NUMERICAL_COLUMNS
    cate_cols = [c for c in df.columns if c not in num_cols and c != "class"]

    # Ensure numerical columns have numeric dtype
    df[num_cols] = df[num_cols].apply(pd.to_numeric, errors="coerce")

    return df, num_cols, cate_cols


# ---------------------------------------------------------------------------
# Pipeline construction
# ---------------------------------------------------------------------------

def build_pipeline(
    num_cols: list[str],
    cate_cols: list[str],
) -> Pipeline:
    """Build a scikit-learn preprocessing + XGBoost classification pipeline.

    Numerical features are imputed with the **median**. Categorical features
    are imputed with the **most frequent** value and then one-hot encoded.

    Parameters
    ----------
    num_cols : list[str]
        Numerical column names.
    cate_cols : list[str]
        Categorical column names.

    Returns
    -------
    sklearn.pipeline.Pipeline
        A fitted-ready pipeline with ``preprocessor`` and ``model`` steps.
    """
    numerical_transformer = SimpleImputer(strategy="median")

    categorical_transformer = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="most_frequent")),
            ("onehot", OneHotEncoder(handle_unknown="ignore", sparse_output=False)),
        ]
    )

    preprocessor = ColumnTransformer(
        transformers=[
            ("num", numerical_transformer, num_cols),
            ("cat", categorical_transformer, cate_cols),
        ]
    )

    model = xgb.XGBClassifier(
        max_depth=3,
        learning_rate=0.1,
        n_estimators=100,
        random_state=RANDOM_STATE,
        eval_metric="logloss",
    )

    return Pipeline(steps=[("preprocessor", preprocessor), ("model", model)])


# ---------------------------------------------------------------------------
# Entrypoint
# ---------------------------------------------------------------------------

def main() -> None:
    """Parse CLI arguments and execute the full training pipeline."""
    parser = argparse.ArgumentParser(
        description="Kidney Disease Detection Training Pipeline",
    )
    parser.add_argument(
        "--data",
        type=str,
        default=DEFAULT_DATA_PATH,
        help="Path to dataset CSV (default: %(default)s)",
    )
    parser.add_argument(
        "--output_dir",
        type=str,
        default=DEFAULT_OUTPUT_DIR,
        help="Directory to save outputs (default: %(default)s)",
    )
    args = parser.parse_args()

    # 1. Load data -------------------------------------------------------
    df, num_cols, cate_cols = load_and_preprocess_data(args.data)

    print("\n--- Missing Values Report ---")
    missing_table = missing_values_table(df)
    print(missing_table)

    X = df.drop(columns=["class"])
    y = df["class"]

    # 2. Split data ------------------------------------------------------
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=TEST_SIZE, random_state=RANDOM_STATE, stratify=y,
    )

    print(f"\nTraining set size: {X_train.shape[0]}")
    print(f"Testing set size: {X_test.shape[0]}")

    # 3. Build and train pipeline ----------------------------------------
    pipeline = build_pipeline(num_cols, cate_cols)
    print("\nTraining XGBoost Pipeline...")
    pipeline.fit(X_train, y_train)

    # 4. Predict and evaluate --------------------------------------------
    y_pred_prob = pipeline.predict_proba(X_test)[:, 1]

    metric = ROCAUCMetric(y_test.values, y_pred_prob, model="XGBoost")
    auc_score = metric.auc()
    print(f"\nTest AUC Score: {auc_score:.4f}")

    # Save ROC curve plot
    os.makedirs(args.output_dir, exist_ok=True)
    plot_path = os.path.join(args.output_dir, "roc_auc_curve.png")
    metric.plot_roc(save_path=plot_path)

    print("\nPipeline execution completed successfully.")


if __name__ == "__main__":
    main()
