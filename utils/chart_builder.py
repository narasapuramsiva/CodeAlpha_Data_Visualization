"""
Visualization Engine for Data Visualization App.
Supports 13 interactive & static chart types built with Plotly, Seaborn, and Matplotlib.
"""

import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st

# Color palette maps for Plotly and Seaborn/Matplotlib
COLOR_PALETTES = {
    "Deep Violet": {"plotly": px.colors.sequential.Purples, "sns": "crest"},
    "Oceanic Blue": {"plotly": px.colors.sequential.Blues, "sns": "mako"},
    "Viridis": {"plotly": px.colors.sequential.Viridis, "sns": "viridis"},
    "Plasma": {"plotly": px.colors.sequential.Plasma, "sns": "plasma"},
    "Sunset Glow": {"plotly": px.colors.sequential.Sunset, "sns": "flare"},
    "Coolwarm": {"plotly": px.colors.diverging.RdBu, "sns": "coolwarm"},
    "Spectral": {"plotly": px.colors.diverging.Spectral, "sns": "Spectral"},
    "Vivid Modern": {"plotly": px.colors.qualitative.Bold, "sns": "Set2"}
}

def render_plotly_chart(fig):
    """Configures and displays a Plotly figure with dark theme styling."""
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(15, 23, 42, 0.6)",
        font=dict(family="Plus Jakarta Sans, sans-serif", color="#CBD5E1"),
        margin=dict(l=40, r=40, t=50, b=40),
        hoverlabel=dict(bgcolor="#1E293B", font_size=13, font_family="Plus Jakarta Sans")
    )
    st.plotly_chart(fig, use_container_width=True)

def generate_chart(df: pd.DataFrame, chart_type: str, x_col: str, y_col: str, palette_name: str = "Deep Violet", engine: str = "Plotly", hue_col: str = None):
    """
    Main router for generating 13 chart types.
    Handles rendering and error prevention.
    """
    if df is None or df.empty:
        st.error("No dataset available to render chart.")
        return

    palette_cfg = COLOR_PALETTES.get(palette_name, COLOR_PALETTES["Deep Violet"])
    
    try:
        if engine == "Plotly":
            _generate_plotly(df, chart_type, x_col, y_col, palette_cfg["plotly"], hue_col)
        else:
            _generate_seaborn(df, chart_type, x_col, y_col, palette_cfg["sns"], hue_col)
    except Exception as e:
        st.error(f"Failed to generate {chart_type}: {str(e)}")

def _generate_plotly(df: pd.DataFrame, chart_type: str, x_col: str, y_col: str, palette, hue_col: str):
    """Builds interactive Plotly charts."""
    
    if chart_type == "Bar Chart":
        if not x_col:
            st.warning("Please select an X-axis column for the Bar Chart.")
            return
        fig = px.bar(
            df, x=x_col, y=y_col if y_col else None,
            color=hue_col if hue_col else (x_col if not y_col else None),
            color_continuous_scale=palette if isinstance(palette, list) else None,
            color_discrete_sequence=palette if isinstance(palette, list) else None,
            title=f"Bar Chart: {x_col}" + (f" vs {y_col}" if y_col else "")
        )
        render_plotly_chart(fig)

    elif chart_type == "Line Chart":
        if not x_col or not y_col:
            st.warning("Line Chart requires both X-axis and Y-axis selection.")
            return
        fig = px.line(
            df, x=x_col, y=y_col, color=hue_col,
            title=f"Line Trend: {y_col} over {x_col}",
            markers=True
        )
        render_plotly_chart(fig)

    elif chart_type == "Pie Chart":
        if not x_col:
            st.warning("Pie Chart requires a categorical X-axis column.")
            return
        val_counts = df[x_col].value_counts().reset_index()
        val_counts.columns = [x_col, "Count"]
        fig = px.pie(
            val_counts, names=x_col, values="Count",
            title=f"Distribution of {x_col}",
            hole=0.4,
            color_discrete_sequence=palette if isinstance(palette, list) else None
        )
        render_plotly_chart(fig)

    elif chart_type == "Scatter Plot":
        if not x_col or not y_col:
            st.warning("Scatter Plot requires both X-axis and Y-axis numeric columns.")
            return
        fig = px.scatter(
            df, x=x_col, y=y_col, color=hue_col if hue_col else y_col,
            color_continuous_scale=palette if isinstance(palette, list) else None,
            title=f"Scatter Analysis: {x_col} vs {y_col}",
            trendline="ols" if pd.api.types.is_numeric_dtype(df[x_col]) and pd.api.types.is_numeric_dtype(df[y_col]) else None
        )
        render_plotly_chart(fig)

    elif chart_type == "Histogram":
        if not x_col:
            st.warning("Histogram requires a numeric X-axis column.")
            return
        fig = px.histogram(
            df, x=x_col, color=hue_col,
            marginal="box",
            title=f"Histogram Frequency Distribution: {x_col}",
            color_discrete_sequence=palette if isinstance(palette, list) else None
        )
        render_plotly_chart(fig)

    elif chart_type == "Box Plot":
        if not x_col:
            st.warning("Box Plot requires at least an X-axis column.")
            return
        fig = px.box(
            df, x=x_col, y=y_col if y_col else None, color=hue_col,
            title=f"Box Plot Outlier Analysis: {x_col}" + (f" by {y_col}" if y_col else ""),
            points="outliers"
        )
        render_plotly_chart(fig)

    elif chart_type == "Heatmap" or chart_type == "Correlation Matrix":
        numeric_df = df.select_dtypes(include=[np.number])
        if numeric_df.empty or numeric_df.shape[1] < 2:
            st.warning("Heatmap / Correlation Matrix requires at least 2 numerical columns.")
            return
        corr = numeric_df.corr().round(2)
        fig = px.imshow(
            corr, text_auto=True, aspect="auto",
            color_continuous_scale=palette if isinstance(palette, list) else "Blues",
            title="Correlation Matrix Heatmap"
        )
        render_plotly_chart(fig)

    elif chart_type == "Count Plot":
        if not x_col:
            st.warning("Count Plot requires a categorical column on X-axis.")
            return
        count_df = df[x_col].value_counts().reset_index()
        count_df.columns = [x_col, "Frequency"]
        fig = px.bar(
            count_df, x=x_col, y="Frequency", color=x_col,
            title=f"Frequency Count Plot: {x_col}",
            color_discrete_sequence=palette if isinstance(palette, list) else None
        )
        render_plotly_chart(fig)

    elif chart_type == "Area Chart":
        if not x_col or not y_col:
            st.warning("Area Chart requires both X-axis and Y-axis selection.")
            return
        fig = px.area(
            df, x=x_col, y=y_col, color=hue_col,
            title=f"Area Chart: {y_col} across {x_col}"
        )
        render_plotly_chart(fig)

    elif chart_type == "Violin Plot":
        if not x_col:
            st.warning("Violin Plot requires at least an X-axis column.")
            return
        fig = px.violin(
            df, x=x_col, y=y_col if y_col else None, color=hue_col,
            box=True, points="all",
            title=f"Violin Distribution: {x_col}" + (f" by {y_col}" if y_col else "")
        )
        render_plotly_chart(fig)

    elif chart_type == "Pair Plot":
        numeric_df = df.select_dtypes(include=[np.number])
        if numeric_df.empty or numeric_df.shape[1] < 2:
            st.warning("Pair Plot requires at least 2 numerical columns.")
            return
        # Limit columns for performance
        cols_to_plot = numeric_df.columns[:5].tolist()
        fig = px.scatter_matrix(
            df, dimensions=cols_to_plot, color=hue_col if hue_col in df.columns else None,
            title="Pairwise Relationship Matrix (Top 5 Numeric Columns)"
        )
        render_plotly_chart(fig)

    elif chart_type == "Distribution Plot":
        if not x_col:
            st.warning("Distribution Plot requires a numeric X-axis column.")
            return
        fig = px.histogram(
            df, x=x_col, color=hue_col,
            marginal="rug", histnorm="density",
            title=f"Probability Density Distribution: {x_col}"
        )
        render_plotly_chart(fig)

def _generate_seaborn(df: pd.DataFrame, chart_type: str, x_col: str, y_col: str, palette_str: str, hue_col: str):
    """Builds Seaborn / Matplotlib static figures."""
    fig, ax = plt.subplots(figsize=(10, 5.5))
    fig.patch.set_facecolor('#0F172A')
    ax.set_facecolor('#1E293B')

    # General styling
    ax.tick_params(colors='#94A3B8', labelsize=10)
    ax.xaxis.label.set_color('#CBD5E1')
    ax.yaxis.label.set_color('#CBD5E1')
    ax.title.set_color('#F8FAFC')
    ax.title.set_fontsize(14)
    ax.title.set_fontweight('bold')
    for spine in ax.spines.values():
        spine.set_color('#334155')

    if chart_type == "Bar Chart":
        sns.barplot(data=df, x=x_col, y=y_col if y_col else None, hue=hue_col, palette=palette_str, ax=ax)
        ax.set_title(f"Bar Chart: {x_col}" + (f" vs {y_col}" if y_col else ""))
        plt.xticks(rotation=45, ha='right')

    elif chart_type == "Line Chart":
        sns.lineplot(data=df, x=x_col, y=y_col, hue=hue_col, palette=palette_str, marker='o', ax=ax)
        ax.set_title(f"Line Chart: {y_col} over {x_col}")
        plt.xticks(rotation=45, ha='right')

    elif chart_type == "Pie Chart":
        counts = df[x_col].value_counts()
        ax.pie(counts, labels=counts.index, autopct='%1.1f%%', colors=sns.color_palette(palette_str, len(counts)))
        ax.set_title(f"Pie Chart: {x_col}")

    elif chart_type == "Scatter Plot":
        sns.scatterplot(data=df, x=x_col, y=y_col, hue=hue_col, palette=palette_str, s=70, ax=ax)
        ax.set_title(f"Scatter Plot: {x_col} vs {y_col}")

    elif chart_type == "Histogram":
        sns.histplot(data=df, x=x_col, hue=hue_col, kde=True, palette=palette_str, ax=ax)
        ax.set_title(f"Histogram & KDE: {x_col}")

    elif chart_type == "Box Plot":
        sns.boxplot(data=df, x=x_col, y=y_col if y_col else None, hue=hue_col, palette=palette_str, ax=ax)
        ax.set_title(f"Box Plot: {x_col}")

    elif chart_type in ["Heatmap", "Correlation Matrix"]:
        numeric_df = df.select_dtypes(include=[np.number])
        if numeric_df.shape[1] >= 2:
            sns.heatmap(numeric_df.corr(), annot=True, fmt=".2f", cmap=palette_str, ax=ax, cbar=True)
            ax.set_title("Correlation Heatmap")
        else:
            st.warning("Need at least 2 numerical columns.")
            plt.close(fig)
            return

    elif chart_type == "Count Plot":
        sns.countplot(data=df, x=x_col, hue=hue_col, palette=palette_str, ax=ax)
        ax.set_title(f"Count Plot: {x_col}")
        plt.xticks(rotation=45, ha='right')

    elif chart_type == "Area Chart":
        if x_col and y_col:
            ax.fill_between(range(len(df)), df[y_col], color='#6C5CE7', alpha=0.5)
            ax.plot(range(len(df)), df[y_col], color='#A29BFE', lw=2)
            ax.set_title(f"Area Chart: {y_col}")

    elif chart_type == "Violin Plot":
        sns.violinplot(data=df, x=x_col, y=y_col if y_col else None, hue=hue_col, palette=palette_str, ax=ax)
        ax.set_title(f"Violin Plot: {x_col}")

    elif chart_type == "Pair Plot":
        numeric_df = df.select_dtypes(include=[np.number])
        if numeric_df.shape[1] >= 2:
            plt.close(fig)
            g = sns.pairplot(df[numeric_df.columns[:4]], palette=palette_str)
            st.pyplot(g.fig)
            return
        else:
            st.warning("Need at least 2 numerical columns.")
            plt.close(fig)
            return

    elif chart_type == "Distribution Plot":
        sns.kdeplot(data=df, x=x_col, hue=hue_col, fill=True, palette=palette_str, ax=ax)
        ax.set_title(f"Distribution Density: {x_col}")

    plt.tight_layout()
    st.pyplot(fig)
    plt.close(fig)
