"""Nudge — Streamlit dashboard. Opens on the Business Problem page."""
from pathlib import Path

import streamlit as st

st.set_page_config(
    page_title='Nudge — Causal Promotion Targeting',
    page_icon='🎯',
    layout='wide',
    initial_sidebar_state='expanded',
)

st.markdown("""
<style>
    .stApp { background-color: #0f0f23; }
    .block-container { background-color: #0f0f23; padding-top: 2rem; }

    section[data-testid="stSidebar"] {
        background-color: #16213e;
        border-right: 1px solid #2c3e50;
    }
    section[data-testid="stSidebar"] * { color: #ecf0f1 !important; }

    h1, h2, h3, h4, p, li { color: #ecf0f1 !important; }
    .stMarkdown { color: #ecf0f1; }

    div[data-testid="metric-container"] {
        background-color: #16213e;
        border: 1px solid #2c3e50;
        border-radius: 8px;
        padding: 1rem;
    }
    div[data-testid="metric-container"] label { color: #95a5a6 !important; }
    div[data-testid="metric-container"] div[data-testid="stMetricValue"] {
        color: #ecf0f1 !important;
        font-size: 1.6rem !important;
    }

    .stDataFrame { background-color: #16213e; }
    .stSlider > div > div > div { background-color: #9b59b6 !important; }

    .stTabs [data-baseweb="tab"] {
        color: #95a5a6;
        background-color: #16213e;
        border-bottom: 2px solid transparent;
    }
    .stTabs [aria-selected="true"] {
        color: #9b59b6 !important;
        border-bottom-color: #9b59b6 !important;
    }

    .stAlert { background-color: #16213e !important; border-color: #2c3e50 !important; }
    .stSelectbox > div > div { background-color: #16213e !important; color: #ecf0f1 !important; }
    .stNumberInput > div > div > input { background-color: #16213e !important; color: #ecf0f1 !important; }
    .streamlit-expanderHeader { color: #ecf0f1 !important; background-color: #16213e !important; }
    .streamlit-expanderContent { background-color: #1a1a2e !important; }
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("## 🎯 Nudge")
    st.markdown("**Causal Promotion Targeting**")
    st.markdown("---")
    st.markdown("""
**Dataset:** Hillstrom Email Marketing RCT
**64,000** customers · **3-arm** RCT
**Outcome:** 2-week conversion
    """)
    st.markdown("---")
    st.caption("Phase 5B · Portfolio Project")

PAGES = Path(__file__).parent / 'pages'

nav = st.navigation(
    [
        st.Page(PAGES / '1_Business_Problem.py', title='Business Problem',
                icon='📊', default=True),
        st.Page(PAGES / '2_Model_Progression.py', title='Model Progression',
                icon='📈'),
        st.Page(PAGES / '3_Who_Gets_Targeted.py', title='Who Gets Targeted?',
                icon='👥'),
        st.Page(PAGES / '4_Budget_Optimizer.py', title='Budget Optimizer',
                icon='💰'),
        st.Page(PAGES / '5_Technical_Deep_Dive.py', title='Technical Deep Dive',
                icon='🔬'),
    ]
)
nav.run()
