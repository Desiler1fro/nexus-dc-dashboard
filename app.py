import streamlit as st

st.set_page_config(
    page_title="Nexus Data Corp — Operations Center",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Custom CSS: dark theme, teal accent ──────────────────────────────────────
st.markdown("""
<style>
    /* Base */
    [data-testid="stAppViewContainer"] {
        background-color: #0d1117;
        color: #e6edf3;
    }
    [data-testid="stSidebar"] {
        background-color: #161b22;
        border-right: 1px solid #1f2d3d;
    }
    /* Sidebar nav text */
    [data-testid="stSidebar"] .css-17lntkn,
    [data-testid="stSidebar"] p,
    [data-testid="stSidebar"] span {
        color: #8b949e;
    }
    /* Metric cards */
    [data-testid="metric-container"] {
        background: #161b22;
        border: 1px solid #1f2d3d;
        border-radius: 6px;
        padding: 16px;
    }
    [data-testid="metric-container"] label {
        color: #00c9a7 !important;
        font-size: 0.75rem !important;
        letter-spacing: 0.1em;
        text-transform: uppercase;
    }
    /* Headers */
    h1, h2, h3 { color: #e6edf3 !important; }
    /* Divider */
    hr { border-color: #1f2d3d; }
    /* Dataframe */
    [data-testid="stDataFrame"] { border: 1px solid #1f2d3d; border-radius: 6px; }
    /* Tabs */
    .stTabs [data-baseweb="tab-list"] { background: #161b22; border-radius: 6px; }
    .stTabs [data-baseweb="tab"] { color: #8b949e; }
    .stTabs [aria-selected="true"] { color: #00c9a7 !important; border-bottom-color: #00c9a7 !important; }
    /* Buttons */
    .stButton > button {
        background: #00c9a7;
        color: #0d1117;
        border: none;
        font-weight: 600;
        border-radius: 4px;
    }
    .stButton > button:hover { background: #00a88d; }
    /* Sidebar title */
    .sidebar-brand {
        font-size: 1.1rem;
        font-weight: 700;
        color: #00c9a7;
        letter-spacing: 0.05em;
        padding: 8px 0 4px 0;
    }
    .sidebar-sub {
        font-size: 0.7rem;
        color: #3d5a6e;
        letter-spacing: 0.1em;
        text-transform: uppercase;
        margin-bottom: 20px;
    }
</style>
""", unsafe_allow_html=True)

# ── Sidebar branding ─────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown('<div class="sidebar-brand">⚡ NEXUS DATA CORP</div>', unsafe_allow_html=True)
    st.markdown('<div class="sidebar-sub">Mérida, Yucatán · Tier III</div>', unsafe_allow_html=True)
    st.markdown("---")
    st.caption("Navigate using the pages above.")
    st.markdown("---")
    st.caption("E-CED-2 · Data Centers · UPY 2026")

# ── Home page content ────────────────────────────────────────────────────────
st.markdown("# ⚡ Nexus Data Corp")
st.markdown("### Operations & Intelligence Center")
st.markdown("---")

col1, col2, col3, col4 = st.columns(4)
col1.metric("Uptime SLA", "99.95%", "+0.02%")
col2.metric("Active Racks", "320", "+12 this quarter")
col3.metric("Capacity", "8 MW", "64% utilized")
col4.metric("PUE", "1.44", "-0.03 vs last year")

st.markdown("---")

st.markdown("""
#### About This Dashboard

**Nexus Data Corp** is a Tier III colocation data center based in **Mérida, Yucatán, México**,
serving fintech, e-commerce, and government clients across the Mexican Southeast.

Use the sidebar to navigate the five operational and intelligence modules:

| Page | Coverage | Unit |
|------|----------|------|
| 🖥️ Operations | Uptime SLA, incident log, MAC processes | U3 |
| ⚡ Energy | PUE trends, consumption, PUE calculator | U3 |
| 🔒 Security | TIA-942 / ISO 27001 compliance checklist | U3 |
| 📊 Market Intelligence | Mexico DC market data, regional hotspots | U4 |
| 🚀 Emerging Technologies | Tech radar, adoption timeline 2024–2030 | U4 |

> **Data sources:** Nexus operational data (fictional, fully defined). Market data from CBRE, 
> Gartner, Statista, and Synergy Research Group (2024–2025 reports).
""")

st.markdown("---")
st.caption("Nexus Data Corp · Internal Operations Dashboard · UPY E-CED-2 · 2026")