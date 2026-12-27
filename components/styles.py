import streamlit as st


def apply_styles():
    st.markdown("""
    <style>
    /* ===== AIOPS COMMAND CENTER — HIGH CONTRAST THEME ===== */

    .stApp {
        background: linear-gradient(135deg, #0b1220 0%, #111c30 55%, #17243a 100%);
        color: #f8fafc !important;
        font-family: 'Inter', sans-serif;
    }

    .stApp, .stApp p, .stApp span, .stApp label,
    .stApp li, .stApp div {
        color: inherit;
    }

    /* Main content */
    .block-container {
        padding-top: 2rem;
        padding-bottom: 3rem;
        max-width: 1500px;
    }

    /* Headings */
    h1, h2, h3, h4, h5 {
        color: #f8fafc !important;
        font-weight: 700 !important;
    }

    p, label, .stMarkdown, .stCaption {
        color: #cbd5e1 !important;
    }

    /* Sidebar */
    [data-testid="stSidebar"] {
        background: #080f1d !important;
        border-right: 1px solid #26364d;
    }

    [data-testid="stSidebar"] * {
        color: #e2e8f0 !important;
    }

    [data-testid="stSidebar"] label,
    [data-testid="stSidebar"] p {
        color: #cbd5e1 !important;
    }

    [data-testid="stSidebar"] [aria-selected="true"] {
        color: #ffffff !important;
    }

    /* KPI cards and containers */
    [data-testid="stMetric"],
    div[data-testid="stVerticalBlockBorderWrapper"] {
        background: linear-gradient(145deg, #172943, #101d31) !important;
        border: 1px solid #334b68 !important;
        border-radius: 16px !important;
        padding: 16px !important;
    }

    [data-testid="stMetricLabel"] {
        color: #cbd5e1 !important;
    }

    [data-testid="stMetricValue"] {
        color: #ffffff !important;
        font-size: 2rem !important;
        font-weight: 750 !important;
    }

    /* Inputs, dropdowns and multiselects */
    .stTextInput input,
    .stNumberInput input,
    .stTextArea textarea,
    .stDateInput input,
    [data-baseweb="select"] > div {
        background: #172943 !important;
        color: #ffffff !important;
        border: 1px solid #526985 !important;
    }

    .stTextInput input::placeholder,
    .stTextArea textarea::placeholder {
        color: #a8b8cc !important;
    }

    [data-baseweb="select"] *,
    [data-baseweb="popover"] * {
        color: #ffffff !important;
    }

    [data-baseweb="popover"] ul {
        background: #172943 !important;
    }

    /* Buttons */
    .stButton button,
    .stDownloadButton button {
        background: #2563eb !important;
        color: #ffffff !important;
        border: 1px solid #3b82f6 !important;
        border-radius: 9px !important;
        font-weight: 600 !important;
    }

    .stButton button:hover,
    .stDownloadButton button:hover {
        background: #1d4ed8 !important;
        border-color: #60a5fa !important;
    }

    /* Tables */
    [data-testid="stDataFrame"],
    [data-testid="stTable"] {
        background: #111e32 !important;
        border: 1px solid #334b68 !important;
        border-radius: 12px !important;
    }

    [data-testid="stDataFrame"] * {
        color: #e2e8f0 !important;
    }

    /* Charts */
    [data-testid="stPlotlyChart"] {
        background: #111e32 !important;
        border: 1px solid #334b68 !important;
        border-radius: 14px !important;
        padding: 10px !important;
    }

    /* Alerts and info boxes */
    [data-testid="stAlert"] {
        border-radius: 12px !important;
    }

    /* Dividers */
    hr {
        border-color: #334155 !important;
    }

    /* Mobile */
    @media (max-width: 768px) {
        .block-container {
            padding: 1rem 0.8rem 2rem 0.8rem;
        }
        h1 {
            font-size: 1.7rem !important;
        }
        [data-testid="stMetricValue"] {
            font-size: 1.5rem !important;
        }
    }
    </style>
    """, unsafe_allow_html=True)
