"""
UI Components & Custom Styling Injector for Data Visualization App.
Renders responsive cards, styled metrics, badges, headers, and CSS themes.
"""

import streamlit as st

def inject_custom_css():
    """Injects custom modern dark/light responsive CSS styles into Streamlit."""
    st.markdown("""
        <style>
        /* Modern Container & Typography Tweaks */
        @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');
        
        html, body, [class*="css"] {
            font-family: 'Plus Jakarta Sans', sans-serif;
        }

        /* Metric Dashboard Cards */
        .metric-card {
            background: linear-gradient(135deg, rgba(30, 41, 59, 0.75) 0%, rgba(15, 23, 42, 0.9) 100%);
            border: 1px solid rgba(255, 255, 255, 0.08);
            border-radius: 14px;
            padding: 20px 22px;
            box-shadow: 0 10px 25px -5px rgba(0, 0, 0, 0.3), 0 8px 10px -6px rgba(0, 0, 0, 0.3);
            backdrop-filter: blur(12px);
            transition: all 0.25s ease-in-out;
            margin-bottom: 12px;
        }

        .metric-card:hover {
            transform: translateY(-4px);
            border-color: rgba(108, 92, 231, 0.4);
            box-shadow: 0 14px 30px -5px rgba(108, 92, 231, 0.25);
        }

        .metric-label {
            font-size: 0.82rem;
            text-transform: uppercase;
            letter-spacing: 0.08em;
            color: #94A3B8;
            font-weight: 600;
            margin-bottom: 6px;
        }

        .metric-value {
            font-size: 1.85rem;
            font-weight: 800;
            color: #F8FAFC;
            line-height: 1.2;
        }

        .metric-subtitle {
            font-size: 0.78rem;
            color: #64748B;
            margin-top: 6px;
        }

        /* Accent Banners & Badges */
        .badge-purple {
            background-color: rgba(108, 92, 231, 0.2);
            color: #A29BFE;
            border: 1px solid rgba(108, 92, 231, 0.4);
            padding: 4px 10px;
            border-radius: 20px;
            font-size: 0.78rem;
            font-weight: 600;
            display: inline-block;
        }

        .badge-green {
            background-color: rgba(16, 185, 129, 0.2);
            color: #34D399;
            border: 1px solid rgba(16, 185, 129, 0.4);
            padding: 4px 10px;
            border-radius: 20px;
            font-size: 0.78rem;
            font-weight: 600;
            display: inline-block;
        }

        .badge-amber {
            background-color: rgba(245, 158, 11, 0.2);
            color: #FBBF24;
            border: 1px solid rgba(245, 158, 11, 0.4);
            padding: 4px 10px;
            border-radius: 20px;
            font-size: 0.78rem;
            font-weight: 600;
            display: inline-block;
        }

        /* Insight Callout Box */
        .insight-card {
            background: rgba(30, 41, 59, 0.6);
            border-left: 4px solid #6C5CE7;
            border-radius: 0 12px 12px 0;
            padding: 16px 20px;
            margin: 12px 0;
            color: #E2E8F0;
        }

        .insight-title {
            font-weight: 700;
            font-size: 1.05rem;
            color: #A29BFE;
            margin-bottom: 6px;
        }

        .insight-body {
            font-size: 0.92rem;
            line-height: 1.5;
            color: #CBD5E1;
        }

        /* Streamlit Sidebar Customization */
        [data-testid="stSidebar"] {
            background-color: #0F172A;
            border-right: 1px solid rgba(255, 255, 255, 0.06);
        }

        </style>
    """, unsafe_allow_html=True)

def render_header(title: str, subtitle: str, icon: str = "📊"):
    """Renders a styled page header banner."""
    st.markdown(f"""
        <div style="padding: 10px 0 25px 0;">
            <h1 style="font-size: 2.2rem; font-weight: 800; margin: 0; color: #F8FAFC; display: flex; align-items: center; gap: 12px;">
                <span>{icon}</span> {title}
            </h1>
            <p style="font-size: 1.02rem; color: #94A3B8; margin-top: 6px; font-weight: 400;">
                {subtitle}
            </p>
        </div>
    """, unsafe_allow_html=True)

def render_metric_card(label: str, value, subtitle: str = None, border_color: str = "#6C5CE7"):
    """Renders a KPI metric card."""
    sub_html = f'<div class="metric-subtitle">{subtitle}</div>' if subtitle else ''
    st.markdown(f"""
        <div class="metric-card" style="border-top: 3px solid {border_color};">
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}</div>
            {sub_html}
        </div>
    """, unsafe_allow_html=True)

def render_insight_card(title: str, content: str, icon: str = "💡", color: str = "#6C5CE7"):
    """Renders a highlighted data insight callout card."""
    st.markdown(f"""
        <div class="insight-card" style="border-left-color: {color};">
            <div class="insight-title">{icon} {title}</div>
            <div class="insight-body">{content}</div>
        </div>
    """, unsafe_allow_html=True)
