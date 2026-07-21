"""
Page 3: Data Storytelling & Automated Executive Insights
Automated statistical summary, correlation highlights, IQR anomaly detection, top categorical leaders, and strategic business recommendations.
Allows saving reports to database.json and downloading text summaries.
"""

import streamlit as st
import pandas as pd

from utils.ui_components import inject_custom_css, render_header, render_insight_card, render_metric_card
from utils.storyteller import generate_data_story
from utils.db_handler import save_report

inject_custom_css()

render_header("Automated Data Storytelling & Insights", "Transform raw dataset metrics into executive narratives, correlation analysis, anomaly warnings, and business action plans.", "📑")

df = st.session_state.get("current_df")
dataset_name = st.session_state.get("dataset_name", "Active Dataset")

if df is None or df.empty:
    st.warning("⚠️ No dataset active. Please load or upload a dataset in Page 1 (Upload & Overview).")
    st.stop()

# Generate or retrieve story from session state
if "data_story" not in st.session_state or st.session_state.data_story is None:
    st.session_state.data_story = generate_data_story(df)

story = st.session_state.data_story

# Executive Insights Header Section
st.markdown("### 💡 Executive Insights Summary")

insights = story.get("business_insights", [])
if insights:
    for idx, insight in enumerate(insights):
        colors = ["#6C5CE7", "#00CEC9", "#00B894", "#FF7675"]
        render_insight_card(f"Insight #{idx+1}", insight, icon="📌", color=colors[idx % len(colors)])
else:
    st.info("Dataset statistics are being processed for narrative generation.")

st.divider()

# Tabbed Analytical Deep Dive
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "🎯 Key Statistics", "🔗 Correlations", "🚨 Outliers (IQR)", "🏆 Top Categories", "🚀 Decision Recommendations"
])

with tab1:
    st.markdown("### 📊 Key Numerical Summaries (Averages, Medians, Extremes)")
    num_summaries = story.get("num_summaries", [])
    if num_summaries:
        summary_df = pd.DataFrame(num_summaries)
        summary_df.columns = ["Column Name", "Max Value", "Min Value", "Mean (Avg)", "Median", "Std Dev"]
        st.dataframe(summary_df, use_container_width=True)
    else:
        st.info("No numerical columns available for summary statistics.")

with tab2:
    st.markdown("### 🔗 High Correlation Relationships (|r| ≥ 0.55)")
    corrs = story.get("high_correlations", [])
    if corrs:
        for c in corrs:
            icon = "📈" if c["corr"] > 0 else "📉"
            st.markdown(f"""
            - {icon} **{c['var1']}** ↔ **{c['var2']}**: Correlation **r = {c['corr']}** ({c['relationship']})
            """)
    else:
        st.info("No strong numerical correlation couplings found in this dataset.")

with tab3:
    st.markdown("### 🚨 IQR Outlier & Statistical Anomaly Detection")
    outliers = story.get("outliers", [])
    if outliers:
        outlier_df = pd.DataFrame(outliers)
        outlier_df.columns = ["Column Name", "Outlier Count", "Outlier %", "Min Outlier", "Max Outlier"]
        st.dataframe(outlier_df, use_container_width=True)
    else:
        st.success("🎉 Zero significant statistical outliers detected using 1.5x IQR bounds.")

with tab4:
    st.markdown("### 🏆 Categorical Performance Leaders")
    cats = story.get("category_leaders", [])
    if cats:
        cat_df = pd.DataFrame(cats)
        cat_df.columns = ["Column Name", "Top Category", "Frequency Count", "Share (%)", "Unique Categories"]
        st.dataframe(cat_df, use_container_width=True)
    else:
        st.info("No categorical columns available.")

with tab5:
    st.markdown("### 🚀 Strategic Decision-Making Recommendations")
    recs = story.get("recommendations", [])
    for idx, rec in enumerate(recs, 1):
        st.markdown(f"""
        <div style="background: rgba(30, 41, 59, 0.7); border: 1px solid rgba(108, 92, 231, 0.3); padding: 14px 18px; border-radius: 10px; margin-bottom: 10px;">
            <strong style="color: #A29BFE;">Recommendation #{idx}:</strong> {rec}
        </div>
        """, unsafe_allow_html=True)

st.divider()

# Save & Export Report Section
st.markdown("### 💾 Save & Export Data Story Report")

col_save1, col_save2 = st.columns([1.5, 1])

with col_save1:
    report_title = st.text_input("Report Title", value=f"Executive Data Story - {dataset_name}")
    if st.button("💾 Save Report to JSON Database", type="primary", use_container_width=True):
        saved_rec = save_report(
            title=report_title,
            dataset_name=dataset_name,
            metrics=st.session_state.get("dataset_stats", {}),
            story_content=story.get("business_insights", []),
            recommendations=story.get("recommendations", [])
        )
        st.success(f"Report saved to `data/database.json`! (ID: {saved_rec['id']})")

with col_save2:
    # Build downloadable markdown text
    report_text = f"# {report_title}\nDataset: {dataset_name}\n\n## Executive Insights\n"
    for ins in story.get("business_insights", []):
        report_text += f"- {ins}\n"
    report_text += "\n## Recommendations\n"
    for r in story.get("recommendations", []):
        report_text += f"- {r}\n"

    st.download_button(
        label="📥 Download Report (.md)",
        data=report_text,
        file_name=f"Data_Story_{dataset_name}.md",
        mime="text/markdown",
        use_container_width=True
    )
