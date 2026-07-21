"""
Statistics & Data Quality Calculator for Data Visualization App.
Computes dataset metadata, metrics, missing values, duplicates, and data quality scores.
"""

import pandas as pd
import numpy as np

def calculate_dataset_stats(df: pd.DataFrame) -> dict:
    """
    Computes summary statistics, metadata, and quality score for a DataFrame.
    """
    if df is None or df.empty:
        return {}

    total_rows = len(df)
    total_cols = len(df.columns)

    numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    categorical_cols = df.select_dtypes(include=['object', 'category', 'bool']).columns.tolist()
    datetime_cols = df.select_dtypes(include=['datetime64', 'datetimetz']).columns.tolist()

    missing_cells = df.isnull().sum().sum()
    total_cells = total_rows * total_cols
    missing_pct = (missing_cells / total_cells * 100) if total_cells > 0 else 0.0

    duplicate_rows = df.duplicated().sum()
    duplicate_pct = (duplicate_rows / total_rows * 100) if total_rows > 0 else 0.0

    memory_bytes = df.memory_usage(deep=True).sum()
    if memory_bytes < 1024 * 1024:
        memory_str = f"{memory_bytes / 1024:.2f} KB"
    else:
        memory_str = f"{memory_bytes / (1024 * 1024):.2f} MB"

    # Data Quality Score calculation (100 base)
    # Deduct points for missing values % and duplicate rows %
    quality_score = 100.0 - (missing_pct * 1.5) - (duplicate_pct * 2.0)
    quality_score = max(0.0, min(100.0, quality_score))

    return {
        "total_rows": total_rows,
        "total_cols": total_cols,
        "numeric_cols": numeric_cols,
        "numeric_count": len(numeric_cols),
        "categorical_cols": categorical_cols,
        "categorical_count": len(categorical_cols),
        "datetime_cols": datetime_cols,
        "datetime_count": len(datetime_cols),
        "missing_cells": int(missing_cells),
        "missing_pct": round(missing_pct, 2),
        "duplicate_rows": int(duplicate_rows),
        "duplicate_pct": round(duplicate_pct, 2),
        "memory_str": memory_str,
        "quality_score": round(quality_score, 1)
    }

def get_column_summary_table(df: pd.DataFrame) -> pd.DataFrame:
    """
    Returns a detailed dataframe summarizing metadata for each column.
    """
    if df is None or df.empty:
        return pd.DataFrame()

    summary_data = []
    total_rows = len(df)

    for col in df.columns:
        col_series = df[col]
        dtype = str(col_series.dtype)
        null_count = int(col_series.isnull().sum())
        non_null_count = total_rows - null_count
        null_pct = round((null_count / total_rows) * 100, 2) if total_rows > 0 else 0.0
        unique_count = col_series.nunique(dropna=True)
        
        mode_val = col_series.mode(dropna=True)
        top_val = str(mode_val.iloc[0]) if not mode_val.empty else "N/A"

        summary_data.append({
            "Column Name": col,
            "Data Type": dtype,
            "Non-Null Count": non_null_count,
            "Missing Count": null_count,
            "Missing %": f"{null_pct}%",
            "Unique Values": unique_count,
            "Most Frequent": top_val
        })

    return pd.DataFrame(summary_data)

def get_missing_values_table(df: pd.DataFrame) -> pd.DataFrame:
    """Returns a filtered table of columns containing missing values."""
    if df is None or df.empty:
        return pd.DataFrame()

    null_counts = df.isnull().sum()
    missing_cols = null_counts[null_counts > 0]

    if missing_cols.empty:
        return pd.DataFrame(columns=["Column Name", "Missing Count", "Missing Percentage (%)"])

    total_rows = len(df)
    missing_df = pd.DataFrame({
        "Column Name": missing_cols.index,
        "Missing Count": missing_cols.values,
        "Missing Percentage (%)": np.round((missing_cols.values / total_rows) * 100, 2)
    }).sort_values(by="Missing Count", ascending=False)

    return missing_df
