# -*- coding: utf-8 -*-
"""
ROC AUC Metric Module
=====================

Provides the :class:`ROCAUCMetric` class for computing the Area Under the
Receiver Operating Characteristic curve and generating publication-ready
ROC curve plots.

Typical usage::

    metric = ROCAUCMetric(y_true, y_scores, model="XGBoost")
    print(metric.auc())
    metric.plot_roc(save_path="roc_curve.png")
"""

from __future__ import annotations

import matplotlib
import matplotlib.pyplot as plt
import numpy as np
from sklearn.metrics import roc_auc_score, roc_curve

# Use non-interactive backend when running headless (CI, servers).
matplotlib.use("Agg")


class ROCAUCMetric:
    """Calculate AUC score and plot / save the ROC curve.

    Parameters
    ----------
    y_test : np.ndarray
        Ground-truth binary labels.
    y_pred_prob : np.ndarray
        Predicted probabilities for the positive class.
    model : str, optional
        Human-readable model name used in plot titles (default ``"model"``).
    """

    def __init__(
        self,
        y_test: np.ndarray,
        y_pred_prob: np.ndarray,
        model: str = "model",
    ) -> None:
        self.y_test = y_test
        self.y_pred_prob = y_pred_prob
        self.model = model

    def auc(self) -> float:
        """Return the ROC AUC score as a Python float."""
        return float(roc_auc_score(self.y_test, self.y_pred_prob))

    def plot_roc(self, save_path: str | None = None) -> None:
        """Plot the ROC curve and optionally save it to disk.

        Parameters
        ----------
        save_path : str or None
            If provided, the figure is saved to this path instead of
            being displayed interactively.
        """
        auc_score = self.auc()
        fpr, tpr, _ = roc_curve(self.y_test, self.y_pred_prob)

        plt.figure()
        plt.plot([0, 1], [0, 1], "k--", label="Random Guess")
        plt.plot(fpr, tpr, label=f"{self.model} (AUC = {auc_score:.2f})")
        plt.xlabel("False Positive Rate")
        plt.ylabel("True Positive Rate")
        plt.legend(loc="lower right")
        plt.title(f"{self.model} — ROC Curve")

        if save_path:
            plt.savefig(save_path, bbox_inches="tight")
            print(f"ROC Curve saved to {save_path}")
        else:
            plt.show()
        plt.close()


# ---------------------------------------------------------------------------
# Backward-compatibility alias (deprecated — use ROCAUCMetric instead)
# ---------------------------------------------------------------------------
roc_auc = ROCAUCMetric