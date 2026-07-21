"""
Automated Data Storyteller & Executive Insights Engine for Data Visualization App.
Generates analytical summaries, correlation highlights, IQR outlier detection, category leaders, and strategic business recommendations.
"""

import pandas as pd
import numpy as np

def generate_data_story(df: pd.DataFrame) -> dict:
    """
    Analyzes a DataFrame and returns structured data storytelling insights,
    key stats, correlations, outliers, category leaders, and decision recommendations.
    """
    if df is None or df.empty:
        return {}

    numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    categorical_cols = df.select_dtypes(include=['object', 'category']).columns.tolist()

    # 1. Key Numerical Extremes & Averages
    col_summaries = []
    for col in numeric_cols:
        series = df[col].dropna()
        if series.empty:
            continue
        col_summaries.append({
            "col_name": col,
            "max": series.max(),
            "min": series.min(),
            "mean": round(series.mean(), 2),
            "median": round(series.median(), 2),
            "std": round(series.std(), 2)
        })

    # 2. Correlation Highlights (|r| > 0.6)
    high_correlations = []
    if len(numeric_cols) >= 2:
        corr_matrix = df[numeric_cols].corr()
        for i in range(len(numeric_cols)):
            for j in range(i + 1, len(numeric_cols)):
                col1, col2 = numeric_cols[i], numeric_cols[j]
                r_val = corr_matrix.loc[col1, col2]
                if abs(r_val) >= 0.55:
                    relationship = "Strong Positive" if r_val > 0.7 else ("Positive" if r_val > 0 else ("Strong Negative" if r_val < -0.7 else "Negative"))
                    high_correlations.append({
                        "var1": col1,
                        "var2": col2,
                        "corr": round(r_val, 2),
                        "relationship": relationship
                    })
        high_correlations = sorted(high_correlations, key=lambda x: abs(x["corr"]), reverse=True)

    # 3. IQR Outlier Detection
    outliers_found = []
    for col in numeric_cols:
        series = df[col].dropna()
        if len(series) < 5:
            continue
        q1 = series.quantile(0.25)
        q3 = series.quantile(0.75)
        iqr = q3 - q1
        lower_bound = q1 - (1.5 * iqr)
        upper_bound = q3 + (1.5 * iqr)
        
        outlier_rows = series[(series < lower_bound) | (series > upper_bound)]
        outlier_count = len(outlier_rows)
        outlier_pct = round((outlier_count / len(series)) * 100, 2)
        
        if outlier_count > 0:
            outliers_found.append({
                "col_name": col,
                "count": outlier_count,
                "pct": outlier_pct,
                "min_outlier": outlier_rows.min(),
                "max_outlier": outlier_rows.max()
            })

    # 4. Category Leaders
    category_insights = []
    for col in categorical_cols:
        counts = df[col].value_counts(dropna=True)
        if not counts.empty:
            top_cat = counts.index[0]
            top_cnt = counts.iloc[0]
            top_pct = round((top_cnt / len(df)) * 100, 1)
            category_insights.append({
                "col_name": col,
                "top_category": str(top_cat),
                "count": int(top_cnt),
                "pct": top_pct,
                "unique_categories": len(counts)
            })

    # 5. Business Domain Insights & Recommendations Generator
    business_insights = []
    recommendations = []

    # High Correlation Insights
    if high_correlations:
        top_corr = high_correlations[0]
        business_insights.append(
            f"Strong analytical coupling observed between **{top_corr['var1']}** and **{top_corr['var2']}** (Correlation r = {top_corr['corr']}). "
            f"Changes in {top_corr['var1']} directly correspond with {top_corr['var2']} trajectory."
        )
        recommendations.append(
            f"Leverage the high predictive relationship between **{top_corr['var1']}** and **{top_corr['var2']}** to optimize forecasting models and operational planning."
        )

    # Outlier Recommendations
    if outliers_found:
        top_outlier = max(outliers_found, key=lambda x: x["count"])
        business_insights.append(
            f"Identified **{top_outlier['count']} statistical anomaly records ({top_outlier['pct']}%)** in **{top_outlier['col_name']}** using Interquartile Range (IQR) boundary filtering."
        )
        recommendations.append(
            f"Investigate extreme anomaly values in **{top_outlier['col_name']}**. Verify if these represent data entry anomalies or key high-value outlier opportunities."
        )

    # Category Leaders Insight
    if category_insights:
        top_cat = category_insights[0]
        business_insights.append(
            f"Dominant categorical concentration in **{top_cat['col_name']}**: **'{top_cat['top_category']}'** accounts for **{top_cat['pct']}%** of all observed entries."
        )
        recommendations.append(
            f"Diversify operational dependencies away from single dominant categories such as **'{top_cat['top_category']}'** in **{top_cat['col_name']}** to balance market segment exposure."
        )

    # Default fallback recommendations if dataset is very simple
    if not recommendations:
        recommendations.append("Continuously maintain dataset cleanliness and minimize null attributes to enhance machine learning model readiness.")
        recommendations.append("Establish periodic automated data quality auditing to preserve integrity across operational pipelines.")

    return {
        "num_summaries": col_summaries,
        "high_correlations": high_correlations,
        "outliers": outliers_found,
        "category_leaders": category_insights,
        "business_insights": business_insights,
        "recommendations": recommendations
    }
