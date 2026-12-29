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

    /* ===== Futuristic refresh ===== */
    .stApp {
        background:
            radial-gradient(circle at 15% 0%, rgba(34,211,238,.16), transparent 38%),
            radial-gradient(circle at 90% 12%, rgba(139,92,246,.18), transparent 40%),
            #070d19;
    }
    .hero {
        border: 1px solid rgba(34,211,238,.35); border-radius: 16px;
        padding: 14px 18px; background: rgba(17,30,50,.75);
        box-shadow: 0 0 24px rgba(34,211,238,.14); margin-bottom: 8px;
    }
    .hero-title {
        font-size: 1.45rem; font-weight: 800;
        background: linear-gradient(90deg,#22d3ee,#a78bfa);
        -webkit-background-clip: text; background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    .hero-sub { font-size: .85rem; color: #a8bdd6; margin-top: 2px; }
    .hero-tag {
        display: inline-block; margin-top: 8px; padding: 2px 10px;
        border-radius: 99px; font-size: .72rem; color: #fcd34d;
        border: 1px solid rgba(252,211,77,.45);
    }
    .red { --tone: #fb7185; }
    .amber { --tone: #fbbf24; }
    .green { --tone: #34d399; }
    .status {
        display: flex; gap: 12px; align-items: center; padding: 14px 16px;
        border-radius: 14px; border: 1px solid var(--tone);
        box-shadow: 0 0 22px -6px var(--tone); margin-bottom: 12px;
    }
    .dot {
        width: 14px; height: 14px; flex: none; border-radius: 50%;
        background: var(--tone); box-shadow: 0 0 12px var(--tone);
        animation: pulse 1.8s infinite;
    }
    @keyframes pulse { 50% { opacity: .35; } }
    @media (prefers-reduced-motion: reduce) { .dot { animation: none; } }
    .kpis { display: grid; grid-template-columns: repeat(4,1fr); gap: 10px; }
    .kpi, .prio {
        background: linear-gradient(145deg, rgba(28,48,80,.85), rgba(14,24,42,.85));
        border: 1px solid #2d4468; border-radius: 14px; padding: 12px 14px;
    }
    .kpi { border-top: 3px solid var(--tone); }
    .kpi b { display: block; font-size: 1.7rem; color: var(--tone); }
    .kpi span { font-size: .78rem; color: #a8bdd6; }
    .prio { border-left: 4px solid var(--tone); margin-bottom: 10px; }
    .prio-top { font-weight: 800; color: #f8fafc; }
    .prio-meta { font-size: .82rem; color: #a8bdd6; margin: 3px 0 8px; }
    .prio-action { color: var(--tone); font-weight: 700; }
    [data-testid="stSidebar"] [role="radiogroup"] label {
        width: 100%; padding: 6px 8px; border-radius: 10px;
    }
    [data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) {
        background: rgba(34,211,238,.14);
        box-shadow: inset 3px 0 0 #22d3ee;
    }
    h2 { font-size: 1.6rem !important; }
    h3 { font-size: 1.25rem !important; }
    @media (max-width: 768px) {
        .kpis { grid-template-columns: repeat(2,1fr); }
        .block-container { padding-top: 3.5rem; }
    }
    </style>
    """, unsafe_allow_html=True)
