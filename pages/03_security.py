import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px

st.set_page_config(page_title="Security · Nexus", page_icon="🔒", layout="wide")

st.markdown("""
<style>
    [data-testid="stAppViewContainer"] { background-color: #0d1117; color: #e6edf3; }
    [data-testid="stSidebar"] { background-color: #161b22; border-right: 1px solid #1f2d3d; }
    [data-testid="metric-container"] {
        background: #161b22; border: 1px solid #1f2d3d;
        border-radius: 6px; padding: 16px;
    }
    [data-testid="metric-container"] label {
        color: #00c9a7 !important; font-size: 0.75rem !important;
        letter-spacing: 0.1em; text-transform: uppercase;
    }
    h1, h2, h3 { color: #e6edf3 !important; }
    hr { border-color: #1f2d3d; }
    .stTabs [data-baseweb="tab-list"] { background: #161b22; border-radius: 6px; }
    .stTabs [data-baseweb="tab"] { color: #8b949e; }
    .stTabs [aria-selected="true"] { color: #00c9a7 !important; border-bottom-color: #00c9a7 !important; }
</style>
""", unsafe_allow_html=True)

st.markdown("## 🔒 Security & Compliance")
st.markdown("**Nexus Data Corp · TIA-942 Tier III · ISO 27001:2022 Certified**")
st.markdown("---")

c1, c2, c3, c4 = st.columns(4)
c1.metric("TIA-942 Compliance", "91%", "+3% vs last audit")
c2.metric("ISO 27001 Controls", "89 / 93", "4 in remediation")
c3.metric("Physical Perimeters", "4", "All active")
c4.metric("Last Audit", "Mar 2026", "Next: Sep 2026")

st.markdown("---")

tab1, tab2, tab3 = st.tabs(["🏗️ TIA-942 Checklist", "📋 ISO 27001 Controls", "🛡️ Physical Security"])

# ── TAB 1: TIA-942 ───────────────────────────────────────────────────────────
with tab1:
    st.markdown("#### TIA-942-B Tier III Compliance — Nexus Mérida Facility")

    tia_data = pd.DataFrame([
        # SITE
        {"Domain": "Site", "Req ID": "S-01", "Requirement": "Location away from flood zones",
         "Status": "✅ Compliant", "Notes": "Parque Industrial Norte, elevation +14m"},
        {"Domain": "Site", "Req ID": "S-02", "Requirement": "No flight paths overhead",
         "Status": "✅ Compliant", "Notes": "12km from Manuel Crescencio airport"},
        {"Domain": "Site", "Req ID": "S-03", "Requirement": "Seismic zone assessment",
         "Status": "✅ Compliant", "Notes": "Yucatán: Zone A (low seismic risk)"},
        # ARCHITECTURAL
        {"Domain": "Architectural", "Req ID": "A-01", "Requirement": "Concrete slab load ≥ 12 kN/m²",
         "Status": "✅ Compliant", "Notes": "Rated 14 kN/m²"},
        {"Domain": "Architectural", "Req ID": "A-02", "Requirement": "Raised floor minimum 45cm",
         "Status": "✅ Compliant", "Notes": "60cm raised floor — Zones A & B"},
        {"Domain": "Architectural", "Req ID": "A-03", "Requirement": "Separate fire compartments per zone",
         "Status": "✅ Compliant", "Notes": "4 fire compartments with 2hr rating"},
        {"Domain": "Architectural", "Req ID": "A-04", "Requirement": "Blast-resistant exterior walls",
         "Status": "⚠️ Partial", "Notes": "Front facade — rear wall standard CMU"},
        # ELECTRICAL
        {"Domain": "Electrical", "Req ID": "E-01", "Requirement": "Dual utility feeds (independent substations)",
         "Status": "✅ Compliant", "Notes": "CFE Zone Norte + Zone Oriente"},
        {"Domain": "Electrical", "Req ID": "E-02", "Requirement": "N+1 UPS configuration",
         "Status": "✅ Compliant", "Notes": "2N UPS — 2 × 4MW Eaton 9395"},
        {"Domain": "Electrical", "Req ID": "E-03", "Requirement": "Generator backup ≥ 48hr fuel",
         "Status": "✅ Compliant", "Notes": "72hr capacity — 4 × 2MW Caterpillar"},
        {"Domain": "Electrical", "Req ID": "E-04", "Requirement": "Automatic transfer switch < 10s",
         "Status": "⚠️ Partial", "Notes": "Generator 2 ATS: 12s (upgrade Q3 2026)"},
        {"Domain": "Electrical", "Req ID": "E-05", "Requirement": "TVSS on all critical circuits",
         "Status": "✅ Compliant", "Notes": "Type 1+2 surge protection installed"},
        # MECHANICAL
        {"Domain": "Mechanical", "Req ID": "M-01", "Requirement": "N+1 cooling redundancy",
         "Status": "✅ Compliant", "Notes": "8 CRAC units — 7 required at peak"},
        {"Domain": "Mechanical", "Req ID": "M-02", "Requirement": "Hot/cold aisle containment",
         "Status": "✅ Compliant", "Notes": "Full containment rows A–J"},
        {"Domain": "Mechanical", "Req ID": "M-03", "Requirement": "ASHRAE A2 temperature range",
         "Status": "✅ Compliant", "Notes": "18–27°C maintained year-round"},
        {"Domain": "Mechanical", "Req ID": "M-04", "Requirement": "Humidity 40–60% RH",
         "Status": "✅ Compliant", "Notes": "45–55% RH — adiabatic humidification"},
        # FIRE SUPPRESSION
        {"Domain": "Fire", "Req ID": "F-01", "Requirement": "FM-200 / inert gas suppression",
         "Status": "✅ Compliant", "Notes": "Novec 1230 — server hall zones"},
        {"Domain": "Fire", "Req ID": "F-02", "Requirement": "VESDA early smoke detection",
         "Status": "✅ Compliant", "Notes": "VESDA LaserFOCUS installed 2023"},
        {"Domain": "Fire", "Req ID": "F-03", "Requirement": "Double interlock pre-action sprinklers",
         "Status": "✅ Compliant", "Notes": "Perimeter areas only"},
        # TELECOM
        {"Domain": "Telecom", "Req ID": "T-01", "Requirement": "Diverse entry points for fiber",
         "Status": "⚠️ Partial", "Notes": "2 entry points — same trench last 200m"},
        {"Domain": "Telecom", "Req ID": "T-02", "Requirement": "Meet-me room separate from server hall",
         "Status": "✅ Compliant", "Notes": "Dedicated MMR — 180m²"},
        {"Domain": "Telecom", "Req ID": "T-03", "Requirement": "Structured cabling TIA-568-C",
         "Status": "✅ Compliant", "Notes": "Cat6A + OM4 fiber"},
    ])

    domain_filter = st.multiselect(
        "Filter by Domain",
        tia_data["Domain"].unique().tolist(),
        default=tia_data["Domain"].unique().tolist()
    )
    tia_filtered = tia_data[tia_data["Domain"].isin(domain_filter)]

    def color_tia_status(val):
        if "Compliant" in val and "Partial" not in val: return "color: #3fb950"
        if "Partial" in val: return "color: #d29922"
        return "color: #f85149"

    st.dataframe(
        tia_filtered.style.applymap(color_tia_status, subset=["Status"]),
        hide_index=True, use_container_width=True, height=420
    )

    compliant = len(tia_data[tia_data["Status"].str.contains("Compliant") & ~tia_data["Status"].str.contains("Partial")])
    partial   = len(tia_data[tia_data["Status"].str.contains("Partial")])
    total_req = len(tia_data)
    score     = (compliant + partial * 0.5) / total_req * 100

    ca, cb, cc = st.columns(3)
    ca.metric("✅ Fully Compliant", f"{compliant}/{total_req}")
    cb.metric("⚠️ Partial", f"{partial}/{total_req}")
    cc.metric("Overall Score", f"{score:.0f}%")

# ── TAB 2: ISO 27001 ─────────────────────────────────────────────────────────
with tab2:
    st.markdown("#### ISO 27001:2022 — Annex A Control Status")

    iso_data = pd.DataFrame([
        {"Clause": "A.5", "Domain": "Organizational Controls",
         "Controls": 37, "Implemented": 35, "Partial": 2, "Gap": 0},
        {"Clause": "A.6", "Domain": "People Controls",
         "Controls": 8, "Implemented": 8, "Partial": 0, "Gap": 0},
        {"Clause": "A.7", "Domain": "Physical Controls",
         "Controls": 14, "Implemented": 13, "Partial": 1, "Gap": 0},
        {"Clause": "A.8", "Domain": "Technological Controls",
         "Controls": 34, "Implemented": 30, "Partial": 3, "Gap": 1},
    ])
    iso_data["Score %"] = (iso_data["Implemented"] + iso_data["Partial"] * 0.5) / iso_data["Controls"] * 100
    iso_data["Score %"] = iso_data["Score %"].round(1)

    col_iso, col_radar = st.columns([1, 1])
    with col_iso:
        st.dataframe(iso_data, hide_index=True, use_container_width=True)

        st.markdown("#### 4 Controls in Remediation")
        gaps = pd.DataFrame([
            {"Control": "A.5.23", "Description": "Information security for use of cloud services",
             "Gap": "Policy not yet updated for multi-cloud", "Target": "Jun 2026"},
            {"Control": "A.5.30", "Description": "ICT readiness for business continuity",
             "Gap": "BCP test not executed in last 12 months", "Target": "May 2026"},
            {"Control": "A.7.4", "Description": "Physical security monitoring",
             "Gap": "Loading dock blind spot — camera upgrade needed", "Target": "Jul 2026"},
            {"Control": "A.8.16", "Description": "Monitoring activities",
             "Gap": "SIEM alert tuning incomplete — high false-positive rate", "Target": "Jun 2026"},
        ])
        st.dataframe(gaps, hide_index=True, use_container_width=True)

    with col_radar:
        categories = iso_data["Domain"].tolist()
        scores     = iso_data["Score %"].tolist()
        categories += [categories[0]]
        scores     += [scores[0]]

        fig_radar = go.Figure(go.Scatterpolar(
            r=scores, theta=categories,
            fill="toself",
            fillcolor="rgba(0,201,167,0.15)",
            line=dict(color="#00c9a7", width=2),
            marker=dict(color="#00c9a7", size=6)
        ))
        fig_radar.update_layout(
            polar=dict(
                bgcolor="#161b22",
                radialaxis=dict(visible=True, range=[80, 100],
                                gridcolor="#1f2d3d", tickcolor="#8b949e",
                                tickfont=dict(color="#8b949e")),
                angularaxis=dict(gridcolor="#1f2d3d", tickcolor="#8b949e",
                                 tickfont=dict(color="#e6edf3"))
            ),
            paper_bgcolor="#0d1117", font_color="#e6edf3",
            height=380, margin=dict(t=40, b=40),
            showlegend=False,
            title=dict(text="ISO 27001 Domain Scores (%)", font_color="#00c9a7")
        )
        st.plotly_chart(fig_radar, use_container_width=True)

# ── TAB 3: Physical Security ──────────────────────────────────────────────────
with tab3:
    st.markdown("#### Physical Security — Defense in Depth (4 Perimeters)")

    perimeters = [
        {
            "layer": "Perimeter 1 — Property Boundary",
            "controls": [
                ("3m anti-climb fence + razor wire", "✅"),
                ("CCTV coverage 100% perimeter", "✅"),
                ("Security guard post 24/7", "✅"),
                ("Vehicle bollards at entry", "✅"),
                ("License plate recognition (LPR)", "✅"),
            ]
        },
        {
            "layer": "Perimeter 2 — Building Envelope",
            "controls": [
                ("Mantrap / airlock entry", "✅"),
                ("Biometric + badge dual-factor", "✅"),
                ("Visitor escort policy", "✅"),
                ("No windows server-side", "✅"),
                ("Reinforced loading dock doors", "✅"),
            ]
        },
        {
            "layer": "Perimeter 3 — Data Hall",
            "controls": [
                ("Badge-only — no visitors", "✅"),
                ("CCTV every 10m aisle", "✅"),
                ("Motion sensors after hours", "✅"),
                ("Anti-tailgating turnstile", "✅"),
                ("Raised floor anti-tamper seals", "⚠️ Partial"),
            ]
        },
        {
            "layer": "Perimeter 4 — Cage / Cabinet",
            "controls": [
                ("Client-controlled smart locks", "✅"),
                ("Audit log every access event", "✅"),
                ("Tamper-evident seals", "✅"),
                ("Individual rack power monitoring", "✅"),
                ("Out-of-band management (IPMI/iDRAC)", "✅"),
            ]
        }
    ]

    col_p1, col_p2 = st.columns(2)
    cols = [col_p1, col_p2, col_p1, col_p2]

    for col, p in zip(cols, perimeters):
        with col:
            st.markdown(f"**{p['layer']}**")
            df_p = pd.DataFrame(p["controls"], columns=["Control", "Status"])
            def color_p(val):
                return "color: #3fb950" if val == "✅" else "color: #d29922"
            st.dataframe(
                df_p.style.applymap(color_p, subset=["Status"]),
                hide_index=True, use_container_width=True, height=210
            )

    st.markdown("---")
    st.markdown("#### Access Log — Last 7 Days (Server Hall)")
    import random
    random.seed(42)
    personnel = ["Ops Tech A", "Ops Tech B", "NOC Engineer", "Facilities Mgr", "Client Rep (escorted)"]
    actions   = ["Entry", "Exit"]
    log_rows  = []
    from datetime import datetime, timedelta
    base = datetime(2026, 4, 16, 6, 0)
    for i in range(40):
        ts = base + timedelta(hours=random.randint(0, 167), minutes=random.randint(0, 59))
        log_rows.append({
            "Timestamp": ts.strftime("%Y-%m-%d %H:%M"),
            "Person": random.choice(personnel),
            "Action": random.choice(actions),
            "Zone": random.choice(["Row A-C", "Row D-F", "Row G-J", "MMR", "NOC"]),
            "Auth Method": random.choice(["Badge + PIN", "Badge + Biometric", "Badge only (NOC)"])
        })
    log_df = pd.DataFrame(log_rows).sort_values("Timestamp", ascending=False)
    st.dataframe(log_df, hide_index=True, use_container_width=True, height=300)

st.markdown("---")
st.caption("Standards: TIA-942-B (2017), ISO/IEC 27001:2022. Last internal audit: March 2026. External audit: Deloitte México.")