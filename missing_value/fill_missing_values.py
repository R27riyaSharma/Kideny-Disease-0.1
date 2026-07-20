# -*- coding: utf-8 -*-
"""
Categorical Imputer Module
===========================

Provides :class:`CategoricalImputer`, a thin wrapper around scikit-learn's
:class:`~sklearn.impute.SimpleImputer` that preserves ``pandas.DataFrame``
structure (column names and index) after imputation.

Typical usage::

    imputer = CategoricalImputer(strategy="most_frequent")
    df_clean = imputer.fit_transform(df_with_missing)
"""

from __future__ import annotations

import numpy as np
import pandas as pd
from sklearn.impute import SimpleImputer


class CategoricalImputer:
    """Impute missing categorical values while preserving DataFrame metadata.

    Parameters
    ----------
    strategy : str, optional
        Imputation strategy forwarded to
        :class:`~sklearn.impute.SimpleImputer` (default ``"most_frequent"``).
    """

    def __init__(self, strategy: str = "most_frequent") -> None:
        self.strategy = strategy
        self.imputer = SimpleImputer(strategy=self.strategy)

    def fit_transform(self, df: pd.DataFrame) -> pd.DataFrame:
        """Fill missing categorical values using the configured strategy.

        Parameters
        ----------
        df : pd.DataFrame or array-like
            Input data containing missing values.

        Returns
        -------
        pd.DataFrame or np.ndarray
            Data with missing values imputed.  Returns a DataFrame when
            the input is a DataFrame; otherwise returns an ndarray.
        """
        if isinstance(df, pd.DataFrame):
            return pd.DataFrame(
                self.imputer.fit_transform(df),
                columns=df.columns,
                index=df.index,
            )

        # Fallback for non-DataFrame inputs
        arr = np.asarray(df)
        if arr.ndim == 1:
            return self.imputer.fit_transform(arr.reshape(-1, 1)).ravel()
        return self.imputer.fit_transform(arr)


# ---------------------------------------------------------------------------
# Backward-compatibility alias (deprecated — use CategoricalImputer instead)
# ---------------------------------------------------------------------------
Categorical_Imputer = CategoricalImputer