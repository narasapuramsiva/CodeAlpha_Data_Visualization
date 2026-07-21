"""
Page 1: Dataset Upload & Structural Overview
Allows uploading CSV/XLSX files, choosing sample datasets, inspecting columns, missing values, duplicates, and tracking upload history.
"""

import streamlit as st
import pandas as pd
import os

from utils.ui_components import inject_custom_css, render_header, render_metric_card
from utils.data_loader import load_dataset, get_sample_dataset
from utils.stats_calculator import calculate_dataset_stats, get_column_summary_table, get_missing_values_table
from utils.storyteller import generate_data_story
from utils.db_handler import add_upload_history_record, get_upload_history, delete_history_record

inject_custom_css()

render_header("Dataset Upload & Quality Hub", "Upload CSV/Excel files or select pre-loaded sample datasets for immediate analytical processing.", "📊")

tab_upload, tab_preview, tab_quality, tab_history = st.tabs([
    "📤 Upload & Select", "👁️ Data Preview", "🛡️ Data Quality & Missing Values", "📜 Upload History (JSON DB)"
])

with tab_upload:
    col_left, col_right = st.columns([1.2, 1])

    with col_left:
        st.markdown("### 📤 Upload New Dataset")
        uploaded_file = st.file_uploader(
            "Choose a CSV or Excel (.xlsx) file",
            type=["csv", "xlsx", "xls"],
            help="Supports CSV and Excel files up to 200MB."
        )

        if uploaded_file is not None:
            if st.button("Process & Load Uploaded Dataset", type="primary", use_container_width=True):
                with st.spinner("Processing file structure..."):
                    df, file_size_kb, err_msg = load_dataset(uploaded_file)
                    if err_msg:
                        st.error(err_msg)
                    else:
                        stats = calculate_dataset_stats(df)
                        st.session_state.current_df = df
                        st.session_state.dataset_name = uploaded_file.name
                        st.session_state.dataset_stats = stats
                        st.session_state.data_story = generate_data_story(df)
                        
                        # Log to JSON Database
                        add_upload_history_record(
                            filename=uploaded_file.name,
                            original_name=uploaded_file.name,
                            rows=stats["total_rows"],
                            cols=stats["total_cols"],
                            missing_pct=stats["missing_pct"],
                            quality_score=stats["quality_score"],
                            file_size_kb=file_size_kb
                        )
                        
                        st.success(f"Successfully loaded '{uploaded_file.name}'! ({stats['total_rows']:,} rows, {stats['total_cols']} columns)")
                        st.rerun()

    with col_right:
        st.markdown("### ⚡ Quick-Start Sample Datasets")
        st.caption("Don't have a file ready? Click below to instantly load curated datasets:")
        
        c1, c2 = st.columns(2)
        with c1:
            if st.button("📈 Global Sales Sample", use_container_width=True):
                df_sample, name_sample = get_sample_dataset("Sales Performance")
                st.session_state.current_df = df_sample
                st.session_state.dataset_name = name_sample
                st.session_state.dataset_stats = calculate_dataset_stats(df_sample)
                st.session_state.data_story = generate_data_story(df_sample)
                st.success("Loaded Global Sales sample dataset!")
                st.rerun()

        with c2:
            if st.button("👥 HR Employee Sample", use_container_width=True):
                df_sample, name_sample = get_sample_dataset("HR Analytics")
                st.session_state.current_df = df_sample
                st.session_state.dataset_name = name_sample
                st.session_state.dataset_stats = calculate_dataset_stats(df_sample)
                st.session_state.data_story = generate_data_story(df_sample)
                st.success("Loaded HR Employee sample dataset!")
                st.rerun()

        if st.session_state.get("current_df") is not None:
            st.divider()
            st.markdown(f"**Currently Active:** `{st.session_state.get('dataset_name')}`")

with tab_preview:
    df = st.session_state.get("current_df")
    if df is not None:
        st.markdown(f"### 🔍 Dataset Preview (`{st.session_state.get('dataset_name')}`)")
        
        row_limit = st.slider("Select row preview limit", min_value=5, max_value=min(1000, len(df)), value=20, step=5)
        st.dataframe(df.head(row_limit), use_container_width=True)

        st.divider()
        st.markdown("### 📋 Detailed Column Metadata Summary")
        summary_table = get_column_summary_table(df)
        st.dataframe(summary_table, use_container_width=True)
    else:
        st.warning("No dataset loaded. Please upload a dataset or select a sample dataset.")

with tab_quality:
    df = st.session_state.get("current_df")
    stats = st.session_state.get("dataset_stats", {})

    if df is not None:
        st.markdown("### 🛡️ Data Integrity & Quality Audit")

        k1, k2, k3, k4 = st.columns(4)
        with k1:
            render_metric_card("Data Quality Score", f"{stats.get('quality_score', 100)}/100", "Composite Health Index", "#00B894")
        with k2:
            render_metric_card("Missing Cells", f"{stats.get('missing_cells', 0):,}", f"{stats.get('missing_pct', 0)}% total cells", "#FF7675")
        with k3:
            render_metric_card("Duplicate Rows", f"{stats.get('duplicate_rows', 0):,}", f"{stats.get('duplicate_pct', 0)}% duplicate rate", "#FDCB6E")
        with k4:
            render_metric_card("Memory Footprint", stats.get('memory_str', 'N/A'), "RAM Usage", "#0984E3")

        st.divider()

        st.markdown("#### ❓ Missing Values Breakdown")
        missing_table = get_missing_values_table(df)
        if not missing_table.empty:
            st.dataframe(missing_table, use_container_width=True)
        else:
            st.success("🎉 Excellent! Zero missing values detected in this dataset.")

        st.divider()

        st.markdown("#### 👯 Duplicate Records Inspector")
        duplicates = df[df.duplicated(keep=False)]
        if not duplicates.empty:
            st.warning(f"Found {len(duplicates)} total rows involved in duplication.")
            st.dataframe(duplicates.head(50), use_container_width=True)
        else:
            st.success("🎉 Zero duplicate rows detected.")
    else:
        st.warning("Please upload a dataset to view data quality statistics.")

with tab_history:
    st.markdown("### 📜 Dataset Upload History Database (`data/history.json`)")
    history_records = get_upload_history()

    if history_records:
        history_df = pd.DataFrame(history_records)
        st.dataframe(
            history_df[["timestamp", "filename", "rows", "cols", "missing_pct", "quality_score", "file_size_kb", "id"]],
            use_container_width=True
        )
        
        st.caption(f"Total uploaded datasets logged in JSON DB: {len(history_records)}")
    else:
        st.info("No upload history logged yet in JSON database.")
