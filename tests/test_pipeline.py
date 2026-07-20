# -*- coding: utf-8 -*-
"""
Unit tests for the Kidney Disease Detection pipeline.

Covers:
- :class:`CategoricalImputer` — categorical imputation correctness
- :func:`missing_values_table` — missing-value report accuracy
- :class:`ROCAUCMetric` — AUC calculation and plot export
- :func:`load_and_preprocess_data` — CSV loading and target encoding
- :func:`build_pipeline` — end-to-end pipeline fit/predict
"""

from __future__ import annotations

import os
import tempfile
import unittest

import numpy as np
import pandas as pd

from metrics.roc_auc import ROCAUCMetric
from missing_value.fill_missing_values import CategoricalImputer
from missing_value.missing_values_table import missing_values_table
from run_pipeline import build_pipeline, load_and_preprocess_data


class TestCategoricalImputer(unittest.TestCase):
    """Verify that CategoricalImputer fills NaN with the most frequent value."""

    def test_fills_with_most_frequent(self) -> None:
        df_missing = pd.DataFrame({"cat_col": ["A", "B", np.nan, "A", np.nan]})
        imputer = CategoricalImputer(strategy="most_frequent")
        df_filled = imputer.fit_transform(df_missing)

        self.assertFalse(df_filled.isnull().any().any())
        self.assertEqual(df_filled.loc[2, "cat_col"], "A")
        self.assertEqual(df_filled.loc[4, "cat_col"], "A")


class TestMissingValuesTable(unittest.TestCase):
    """Verify the missing-values diagnostic report."""

    def test_report_accuracy(self) -> None:
        df_test = pd.DataFrame(
            {"col1": [1, 2, np.nan], "col2": [1, np.nan, np.nan], "col3": [1, 2, 3]}
        )
        table = missing_values_table(df_test)

        # Only col1 and col2 have missing values
        self.assertEqual(table.shape[0], 2)
        self.assertIn("col2", table.index)
        self.assertIn("col1", table.index)
        self.assertNotIn("col3", table.index)
        self.assertEqual(table.loc["col2", "Missing Values"], 2)
        self.assertAlmostEqual(
            table.loc["col1", "% of Total Values"], 33.33, places=2
        )


class TestROCAUCMetric(unittest.TestCase):
    """Verify AUC computation and ROC curve export."""

    def setUp(self) -> None:
        self.y_test = np.array([0, 0, 1, 1])
        self.y_pred = np.array([0.1, 0.2, 0.8, 0.9])
        self.metric = ROCAUCMetric(self.y_test, self.y_pred, model="TestModel")

    def test_perfect_auc(self) -> None:
        self.assertEqual(self.metric.auc(), 1.0)

    def test_plot_saves_file(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            plot_path = os.path.join(tmpdir, "test_roc.png")
            self.metric.plot_roc(save_path=plot_path)
            self.assertTrue(os.path.exists(plot_path))


class TestDataLoader(unittest.TestCase):
    """Verify CSV loading, sentinel replacement, and target encoding."""

    def setUp(self) -> None:
        self.mock_data = pd.DataFrame(
            {
                "age": ["48", "7", "?", "62", "48"],
                "bp": ["80", "50", "80", "80", "70"],
                "sg": ["1.020", "1.020", "1.010", "1.005", "1.010"],
                "al": ["1", "4", "2", "4", "2"],
                "su": ["0", "0", "3", "0", "0"],
                "rbc": ["?", "?", "normal", "normal", "normal"],
                "pc": ["normal", "normal", "normal", "abnormal", "normal"],
                "pcc": ["notpresent"] * 4 + ["notpresent"],
                "ba": ["notpresent"] * 5,
                "bgr": ["121", "?", "423", "117", "106"],
                "bu": ["36", "18", "53", "56", "26"],
                "sc": ["1.2", "0.8", "1.8", "3.8", "1.4"],
                "sod": ["?", "?", "?", "111", "?"],
                "pot": ["?", "?", "?", "2.5", "?"],
                "hemo": ["15.4", "11.3", "9.6", "11.2", "11.6"],
                "pcv": ["44", "38", "31", "32", "35"],
                "wc": ["7800", "6000", "7500", "6700", "7300"],
                "rc": ["5.2", "?", "?", "3.9", "4.6"],
                "htn": ["yes", "no", "no", "yes", "no"],
                "dm": ["yes", "no", "yes", "no", "no"],
                "cad": ["no"] * 5,
                "appet": ["good", "good", "poor", "poor", "good"],
                "pe": ["no", "no", "no", "yes", "no"],
                "ane": ["no", "no", "yes", "yes", "no"],
                "class": ["ckd", "ckd", "ckd", "ckd", "notckd"],
            }
        )
        self.temp_dir = tempfile.TemporaryDirectory()
        self.temp_csv_path = os.path.join(self.temp_dir.name, "mock_ckd.csv")
        self.mock_data.to_csv(self.temp_csv_path, index=False, header=False)

    def tearDown(self) -> None:
        self.temp_dir.cleanup()

    def test_row_count_and_target_mapping(self) -> None:
        df, _, _ = load_and_preprocess_data(self.temp_csv_path)
        self.assertEqual(df.shape[0], 5)
        self.assertEqual(df.loc[0, "class"], 1)  # ckd → 1
        self.assertEqual(df.loc[4, "class"], 0)  # notckd → 0

    def test_sentinel_replacement(self) -> None:
        df, _, _ = load_and_preprocess_data(self.temp_csv_path)
        self.assertTrue(pd.isna(df.loc[2, "age"]))
        self.assertTrue(pd.isna(df.loc[0, "rbc"]))


class TestPipelineBuildAndFit(unittest.TestCase):
    """Verify that the full pipeline can fit and predict."""

    def setUp(self) -> None:
        self.mock_data = pd.DataFrame(
            {
                "age": ["48", "7", "?", "62", "48"],
                "bp": ["80", "50", "80", "80", "70"],
                "sg": ["1.020", "1.020", "1.010", "1.005", "1.010"],
                "al": ["1", "4", "2", "4", "2"],
                "su": ["0", "0", "3", "0", "0"],
                "rbc": ["?", "?", "normal", "normal", "normal"],
                "pc": ["normal", "normal", "normal", "abnormal", "normal"],
                "pcc": ["notpresent"] * 4 + ["notpresent"],
                "ba": ["notpresent"] * 5,
                "bgr": ["121", "?", "423", "117", "106"],
                "bu": ["36", "18", "53", "56", "26"],
                "sc": ["1.2", "0.8", "1.8", "3.8", "1.4"],
                "sod": ["?", "?", "?", "111", "?"],
                "pot": ["?", "?", "?", "2.5", "?"],
                "hemo": ["15.4", "11.3", "9.6", "11.2", "11.6"],
                "pcv": ["44", "38", "31", "32", "35"],
                "wc": ["7800", "6000", "7500", "6700", "7300"],
                "rc": ["5.2", "?", "?", "3.9", "4.6"],
                "htn": ["yes", "no", "no", "yes", "no"],
                "dm": ["yes", "no", "yes", "no", "no"],
                "cad": ["no"] * 5,
                "appet": ["good", "good", "poor", "poor", "good"],
                "pe": ["no", "no", "no", "yes", "no"],
                "ane": ["no", "no", "yes", "yes", "no"],
                "class": ["ckd", "ckd", "ckd", "ckd", "notckd"],
            }
        )
        self.temp_dir = tempfile.TemporaryDirectory()
        self.temp_csv_path = os.path.join(self.temp_dir.name, "mock_ckd.csv")
        self.mock_data.to_csv(self.temp_csv_path, index=False, header=False)

    def tearDown(self) -> None:
        self.temp_dir.cleanup()

    def test_pipeline_predicts(self) -> None:
        df, num_cols, cate_cols = load_and_preprocess_data(self.temp_csv_path)
        X = df.drop(columns=["class"])
        y = df["class"]

        pipeline = build_pipeline(num_cols, cate_cols)
        pipeline.fit(X, y)

        preds = pipeline.predict(X)
        self.assertEqual(len(preds), 5)

        pred_probs = pipeline.predict_proba(X)
        self.assertEqual(pred_probs.shape, (5, 2))


if __name__ == "__main__":
    unittest.main()
