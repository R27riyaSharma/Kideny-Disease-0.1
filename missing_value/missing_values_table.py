# -*- coding: utf-8 -*-
"""
Missing Values Table Module
============================

Provides :func:`missing_values_table`, a diagnostic utility that generates
a summary of missing values (count and percentage) for every column in a
``pandas.DataFrame``.

Typical usage::

    report = missing_values_table(df)
    print(report)
"""

from __future__ import annotations

import pandas as pd


def missing_values_table(df: pd.DataFrame) -> pd.DataFrame:
    """Return a summary table of columns with missing values.

    The table includes the absolute count and percentage of missing values
    per column, sorted by percentage descending.  Columns with zero
    missing values are excluded.

    Parameters
    ----------
    df : pd.DataFrame
        Input DataFrame to analyse.

    Returns
    -------
    pd.DataFrame
        Two-column DataFrame with ``"Missing Values"`` and
        ``"% of Total Values"`` for each column that contains at least
        one missing entry.
    """
    mis_val = df.isnull().sum()
    mis_val_percent = 100 * mis_val / len(df)

    mis_val_table = pd.concat([mis_val, mis_val_percent], axis=1).rename(
        columns={0: "Missing Values", 1: "% of Total Values"}
    )

    # Keep only columns that actually have missing values
    mis_val_table = (
        mis_val_table[mis_val_table["% of Total Values"] != 0]
        .sort_values("% of Total Values", ascending=False)
        .round(2)
    )

    print(
        f"Your selected dataframe has {df.shape[1]} columns.\n"
        f"There are {mis_val_table.shape[0]} columns that have missing values."
    )

    return mis_val_table