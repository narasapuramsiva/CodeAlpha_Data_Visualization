"""
Page 4: History & Saved Reports Manager
View, manage, and delete dataset upload history (history.json) and saved data story reports (database.json).
"""

import streamlit as st
import pandas as pd

from utils.ui_components import inject_custom_css, render_header
from utils.db_handler import get_upload_history, get_saved_reports, delete_history_record, delete_report

inject_custom_css()

render_header("History & Reports Manager", "Manage persisted upload logs in history.json and explore saved executive reports in database.json.", "📜")

tab1, tab2 = st.tabs(["📜 Upload History (`data/history.json`)", "📑 Saved Reports (`data/database.json`)"])

with tab1:
    st.markdown("### 📤 Upload History Records")
    uploads = get_upload_history()

    if uploads:
        df_uploads = pd.DataFrame(uploads)
        st.dataframe(
            df_uploads[["id", "timestamp", "filename", "rows", "cols", "missing_pct", "quality_score", "file_size_kb"]],
            use_container_width=True
        )

        st.divider()
        st.markdown("#### 🗑️ Delete History Record")
        del_id = st.selectbox("Select Record ID to remove from history.json", [u["id"] for u in uploads])
        if st.button("Delete History Entry"):
            if delete_history_record(del_id):
                st.success(f"Removed record {del_id}")
                st.rerun()
    else:
        st.info("No upload history logged in `data/history.json` yet.")

with tab2:
    st.markdown("### 📑 Saved Data Story Reports")
    reports = get_saved_reports()

    if reports:
        for rep in reports:
            with st.expander(f"📌 {rep.get('title')} | Dataset: {rep.get('dataset_name')} ({rep.get('timestamp')})"):
                st.markdown(f"**Report ID:** `{rep.get('id')}`")
                
                st.markdown("#### 💡 Key Insights:")
                for ins in rep.get("story_content", []):
                    st.markdown(f"- {ins}")

                st.markdown("#### 🚀 Recommendations:")
                for rec in rep.get("recommendations", []):
                    st.markdown(f"- {rec}")

                if st.button(f"Delete Report {rep.get('id')}", key=f"del_{rep.get('id')}"):
                    if delete_report(rep.get('id')):
                        st.success(f"Deleted report {rep.get('id')}")
                        st.rerun()
    else:
        st.info("No reports saved yet. Generate and save a report in Page 3 (Data Story & Insights).")
