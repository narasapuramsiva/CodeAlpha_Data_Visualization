"""
Page 2: Interactive Chart Studio
Supports 13 interactive & static chart types, custom color palettes, X/Y column selection, dynamic filtering, and rendering toggles.
"""

import streamlit as st
import pandas as pd
import numpy as np

from utils.ui_components import inject_custom_css, render_header
from utils.chart_builder import generate_chart, COLOR_PALETTES

inject_custom_css()

render_header("Interactive Chart Studio", "Explore 13 chart types with customizable color themes, axes, rendering engines, and real-time filters.", "📈")

df = st.session_state.get("current_df")

if df is None or df.empty:
    st.warning("⚠️ No dataset active. Please load or upload a dataset in Page 1 (Upload & Overview).")
    st.stop()

# Interactive Controls Toolbar
st.markdown("### 🎛️ Chart Controls & Customization")

col_ctrl1, col_ctrl2, col_ctrl3, col_ctrl4 = st.columns(4)

chart_types = [
    "Bar Chart", "Line Chart", "Pie Chart", "Scatter Plot",
    "Histogram", "Box Plot", "Heatmap", "Correlation Matrix",
    "Count Plot", "Area Chart", "Violin Plot", "Pair Plot", "Distribution Plot"
]

all_columns = df.columns.tolist()
numeric_columns = df.select_dtypes(include=[np.number]).columns.tolist()
categorical_columns = df.select_dtypes(include=['object', 'category']).columns.tolist()

with col_ctrl1:
    selected_chart = st.selectbox("📊 Select Chart Type", chart_types, index=0)

with col_ctrl2:
    engine_choice = st.radio("⚡ Rendering Engine", ["Plotly (Interactive)", "Seaborn (Static)"], horizontal=True)
    engine = "Plotly" if "Plotly" in engine_choice else "Seaborn"

with col_ctrl3:
    palette_choice = st.selectbox("🎨 Color Palette Theme", list(COLOR_PALETTES.keys()), index=0)

with col_ctrl4:
    hue_choice = st.selectbox("🌈 Color Grouping (Hue / Category)", ["None"] + all_columns, index=0)
    hue_val = None if hue_choice == "None" else hue_choice

st.divider()

# Axis Selection Row
col_ax1, col_ax2 = st.columns(2)

with col_ax1:
    # Select appropriate default X column
    x_default = all_columns[0] if all_columns else None
    selected_x = st.selectbox("🎯 X-Axis Column", all_columns, index=0 if all_columns else None)

with col_ax2:
    # Select appropriate default Y column
    y_options = ["None"] + all_columns
    selected_y = st.selectbox("📈 Y-Axis Column (Optional / Required for 2D)", y_options, index=1 if len(y_options) > 1 else 0)
    selected_y_val = None if selected_y == "None" else selected_y

# Dynamic Filter Expander
with st.expander("🔍 Filter Dataset (Dynamic Data Slicing)", expanded=False):
    st.markdown("Apply filters to narrow down dataset records before visualization:")
    
    filtered_df = df.copy()
    f_cols = st.columns(min(3, max(1, len(numeric_columns))))

    # Add numeric range sliders for top numeric columns
    for idx, col in enumerate(numeric_columns[:3]):
        with f_cols[idx % 3]:
            min_val = float(df[col].min())
            max_val = float(df[col].max())
            if min_val < max_val:
                val_range = st.slider(f"Filter {col}", min_val, max_val, (min_val, max_val))
                filtered_df = filtered_df[(filtered_df[col] >= val_range[0]) & (filtered_df[col] <= val_range[1])]

    # Add categorical multi-select filters
    if categorical_columns:
        cat_col = categorical_columns[0]
        unique_cats = df[cat_col].dropna().unique().tolist()
        selected_cats = st.multiselect(f"Filter by {cat_col}", unique_cats, default=unique_cats)
        if selected_cats:
            filtered_df = filtered_df[filtered_df[cat_col].isin(selected_cats)]

    st.caption(f"Filtered Records: {len(filtered_df):,} / {len(df):,} ({round(len(filtered_df)/len(df)*100, 1)}% of total)")

st.divider()

# Render Chart Canvas
st.markdown(f"### 🎨 Rendered Visual: {selected_chart}")
generate_chart(
    df=filtered_df,
    chart_type=selected_chart,
    x_col=selected_x,
    y_col=selected_y_val,
    palette_name=palette_choice,
    engine=engine,
    hue_col=hue_val
)
