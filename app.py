"""
Data Visualization, Dashboard
Main Streamlit Application Entry Point.
"""

import streamlit as st
import os

# Page Configuration
st.set_page_config(
    page_title="DataViz Studio & ",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

from utils.ui_components import inject_custom_css, render_header, render_metric_card, render_insight_card
from utils.data_loader import load_dataset, get_sample_dataset
from utils.stats_calculator import calculate_dataset_stats
from utils.storyteller import generate_data_story

# Inject UI CSS theme
inject_custom_css()

# Session State Initialization
if "current_df" not in st.session_state or st.session_state.current_df is None:
    sample_df, sample_name = get_sample_dataset("Sales Performance")
    st.session_state.current_df = sample_df
    st.session_state.dataset_name = sample_name
    st.session_state.dataset_stats = calculate_dataset_stats(sample_df)
    st.session_state.data_story = generate_data_story(sample_df)

# Sidebar Navigation Header & Active Dataset Badge
with st.sidebar:
    st.markdown("### 📊 DataViz Studio")
    st.caption("Automated Analytics & Storytelling Engine")
    
    st.divider()
    
    st.markdown("#### 📁 Active Dataset")
    st.info(f"**{st.session_state.get('dataset_name', 'No Dataset Loaded')}**")
    
    if st.session_state.get("current_df") is not None:
        stats = st.session_state.get("dataset_stats", {})
        st.markdown(f"""
        - **Rows:** {stats.get('total_rows', 0):,}
        - **Cols:** {stats.get('total_cols', 0)}
        - **Quality:** {stats.get('quality_score', 0)}/100
        """)
    
    st.divider()
    st.caption("🚀 Render Compatible | Python & Streamlit")

# Main Content Hero Section
render_header(
    title="Data Visualization ",
    subtitle="Transform raw datasets into interactive dashboards, statistical charts, and automated business stories.",
    icon="⚡"
)

# Quick Overview KPI Row
df = st.session_state.get("current_df")
stats = st.session_state.get("dataset_stats", {})

col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    render_metric_card("Total Rows", f"{stats.get('total_rows', 0):,}", "Dataset Record Count", "#6C5CE7")

with col2:
    render_metric_card("Total Columns", stats.get('total_cols', 0), f"{stats.get('numeric_count', 0)} Num / {stats.get('categorical_count', 0)} Cat", "#00CEC9")

with col3:
    render_metric_card("Data Quality", f"{stats.get('quality_score', 100)}%", "Health Index Score", "#00B894")

with col4:
    render_metric_card("Missing Data", f"{stats.get('missing_pct', 0)}%", f"{stats.get('missing_cells', 0)} Null Cells", "#FF7675")

with col5:
    render_metric_card("Duplicates", f"{stats.get('duplicate_rows', 0):,}", f"{stats.get('duplicate_pct', 0)}% of total", "#FDCB6E")

st.divider()

# Platform Feature Highlights Grid
st.markdown("### 🛠️ Platform Features & Capabilities")

f1, f2, f3, f4 = st.columns(4)

with f1:
    st.markdown("""
        #### 1. 📁 Dataset Hub
        - Upload CSV & Excel (.xlsx) files
        - Full structure preview & data types
        - Missing values & duplicate inspector
        - JSON database upload history logging
    """)

with f2:
    st.markdown("""
        #### 2. 📈 Chart Studio
        - 13 Interactive & Static Chart Types
        - Plotly & Seaborn rendering engines
        - X/Y Axis, Hue, and Palette pickers
        - Real-time dynamic column filters
    """)

with f3:
    st.markdown("""
        #### 3. 📑 Data Storytelling
        - Automated executive summary
        - IQR statistical outlier detection
        - High correlation relationship discovery
        - Strategic decision recommendations
    """)

with f4:
    st.markdown("""
        #### 4. 📜 Database & Reports
        - JSON persistent storage engine
        - Save generated story reports
        - Export report summaries
        - Audit trail & database status
    """)

st.divider()

# Executive Summary Snapshot
story = st.session_state.get("data_story", {})
if story.get("business_insights"):
    st.markdown("### 💡 Active Dataset Executive Story Preview")
    for insight in story.get("business_insights", [])[:2]:
        render_insight_card("Analytical Insight", insight, icon="💡", color="#6C5CE7")

st.markdown("""
    <div style="text-align: center; padding: 25px 0 10px 0; color: #64748B; font-size: 0.88rem;">
        Data Visualization & Storytelling Platform • Created with Python, Streamlit, Plotly & Seaborn
    </div>
""", unsafe_allow_html=True)
