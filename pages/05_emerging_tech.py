import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
import math

st.set_page_config(page_title="Emerging Tech · Nexus", page_icon="🚀", layout="wide")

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

st.markdown("## 🚀 Emerging Technologies")
st.markdown("**Data Center Technology Radar — Nexus Strategic Outlook 2024–2030**")
st.markdown("---")

tab1, tab2, tab3 = st.tabs(["🎯 Technology Radar", "📅 Adoption Timeline", "💡 Strategic Recommendations"])

# ── Technology data ───────────────────────────────────────────────────────────
tech_data = [
    # (name, quadrant, ring, impact, description)
    ("AI Accelerators (GPU/TPU)", "Infrastructure", "Adopt", 95, "NVIDIA H100/H200 GPU clusters — already critical for AI workloads"),
    ("Liquid Cooling (Direct)", "Cooling", "Adopt", 90, "Direct liquid cooling mandatory for 300W+ TDP chips"),
    ("NVMe over Fabric (NVMe-oF)", "Networking", "Adopt", 78, "Sub-millisecond storage networking replacing SAN"),
    ("400G / 800G Ethernet", "Networking", "Adopt", 85, "High-bandwidth spine-leaf for AI cluster interconnects"),
    ("Immersion Cooling", "Cooling", "Trial", 82, "Single/two-phase immersion — niche but growing for HPC"),
    ("Software-Defined Power (SDP)", "Infrastructure", "Trial", 70, "Dynamic power capping per rack via API"),
    ("eBPF Observability", "Operations", "Trial", 65, "Kernel-level network/perf tracing without overhead"),
    ("AI-Driven DCIM", "Operations", "Trial", 75, "Predictive maintenance, anomaly detection in facility ops"),
    ("Fuel Cell Backup (H2)", "Infrastructure", "Assess", 60, "Hydrogen fuel cells replacing diesel generators"),
    ("Rear-Door Heat Exchangers", "Cooling", "Assess", 72, "Passive/active RDHx for hot-aisle capture"),
    ("Quantum-Safe Cryptography", "Security", "Assess", 68, "NIST PQC standards — CRYSTALS-Kyber, Dilithium"),
    ("Chiplet Architecture Hosting", "Infrastructure", "Assess", 55, "AMD/Intel chiplet servers — new thermal profiles"),
    ("Digital Twin (Facility)", "Operations", "Assess", 63, "Real-time 3D model of DC for simulation/planning"),
    ("Optical Compute Interconnects", "Networking", "Hold", 45, "Co-packaged optics — promising but not production-ready"),
    ("Edge AI Inferencing Pods", "Infrastructure", "Hold", 50, "Micro-DC pods for 5G edge — evaluating ROI"),
    ("Free Cooling (Adiabatic)", "Cooling", "Adopt", 80, "Nexus 2027 expansion — high ROI in Yucatán dry season"),
]

df_tech = pd.DataFrame(tech_data, columns=["Technology", "Quadrant", "Ring", "Impact", "Description"])

# ── TAB 1: Radar ─────────────────────────────────────────────────────────────
with tab1:
    st.markdown("#### Nexus Technology Radar — Q2 2026")

    ring_order = {"Adopt": 0, "Trial": 1, "Assess": 2, "Hold": 3}
    ring_radius = {"Adopt": 1.0, "Trial": 2.0, "Assess": 3.0, "Hold": 4.0}
    ring_colors = {"Adopt": "#00c9a7", "Trial": "#3fb950", "Assess": "#d29922", "Hold": "#f85149"}
    quad_angles = {"Infrastructure": 0, "Cooling": 90, "Networking": 180, "Operations": 270, "Security": 45}

    import random
    random.seed(123)

    fig_radar = go.Figure()

    # Ring circles (background)
    for ring, r in ring_radius.items():
        theta = list(range(0, 361, 5))
        fig_radar.add_trace(go.Scatterpolar(
            r=[r] * len(theta), theta=theta, mode="lines",
            line=dict(color=ring_colors[ring], width=1, dash="dot"),
            showlegend=False, hoverinfo="skip"
        ))
        fig_radar.add_trace(go.Scatterpolar(
            r=[r + 0.05], theta=[10],
            mode="text", text=[ring],
            textfont=dict(color=ring_colors[ring], size=10),
            showlegend=False, hoverinfo="skip"
        ))

    # Quadrant separators
    for angle in [0, 90, 180, 270]:
        fig_radar.add_trace(go.Scatterpolar(
            r=[0, 4.5], theta=[angle, angle], mode="lines",
            line=dict(color="#1f2d3d", width=1),
            showlegend=False, hoverinfo="skip"
        ))

    # Tech blips
    quad_base_angles = {"Infrastructure": 30, "Cooling": 120, "Networking": 210,
                        "Operations": 300, "Security": 60}
    for _, row in df_tech.iterrows():
        r_base = ring_radius[row["Ring"]] - 0.5
        angle_base = quad_base_angles.get(row["Quadrant"], 45)
        r_jitter     = r_base + random.uniform(-0.35, 0.35)
        angle_jitter = angle_base + random.uniform(-35, 35)

        fig_radar.add_trace(go.Scatterpolar(
            r=[r_jitter], theta=[angle_jitter],
            mode="markers+text",
            marker=dict(size=12, color=ring_colors[row["Ring"]],
                        line=dict(color="#0d1117", width=1.5)),
            text=[row["Technology"][:18]],
            textposition="top center",
            textfont=dict(size=8, color="#e6edf3"),
            name=row["Technology"],
            hovertemplate=f"<b>{row['Technology']}</b><br>Ring: {row['Ring']}<br>Quadrant: {row['Quadrant']}<br>Impact: {row['Impact']}%<br>{row['Description']}<extra></extra>"
        ))

    fig_radar.update_layout(
        polar=dict(
            bgcolor="#161b22",
            radialaxis=dict(visible=False, range=[0, 4.8]),
            angularaxis=dict(visible=False)
        ),
        paper_bgcolor="#0d1117", font_color="#e6edf3",
        height=560, margin=dict(t=40, b=40),
        showlegend=False,
    )

    col_radar, col_legend = st.columns([2, 1])
    with col_radar:
        st.plotly_chart(fig_radar, use_container_width=True)

    with col_legend:
        st.markdown("#### Ring Definitions")
        for ring, color in ring_colors.items():
            descs = {
                "Adopt": "Use in production — proven ROI, low risk",
                "Trial": "Pilot in non-critical systems",
                "Assess": "Research & evaluate — watch closely",
                "Hold": "Not recommended now — immature or unclear ROI"
            }
            st.markdown(f"<span style='color:{color}'>● **{ring}**</span> — {descs[ring]}", unsafe_allow_html=True)
            st.markdown("")

        st.markdown("#### Quadrant Guide")
        for q in ["Infrastructure", "Cooling", "Networking", "Operations", "Security"]:
            st.markdown(f"**{q}**")

        st.markdown("#### Filter by Ring")
        ring_filter = st.multiselect("", ["Adopt", "Trial", "Assess", "Hold"],
                                     default=["Adopt", "Trial", "Assess", "Hold"])
        filtered = df_tech[df_tech["Ring"].isin(ring_filter)]
        st.dataframe(filtered[["Technology", "Ring", "Impact"]],
                     hide_index=True, use_container_width=True, height=300)

# ── TAB 2: Adoption Timeline ──────────────────────────────────────────────────
with tab2:
    st.markdown("#### Technology Adoption Timeline — 2024 to 2030")

    timeline_data = [
        ("AI Accelerators (GPU/TPU)", 2023, 2026, "Infrastructure", "🔴 Critical now"),
        ("400G / 800G Ethernet", 2024, 2027, "Networking", "🔴 Critical now"),
        ("Liquid Cooling (Direct)", 2024, 2027, "Cooling", "🔴 Critical now"),
        ("Free Cooling (Adiabatic)", 2025, 2028, "Cooling", "🟡 In progress"),
        ("AI-Driven DCIM", 2025, 2028, "Operations", "🟡 Piloting"),
        ("NVMe over Fabric", 2024, 2026, "Networking", "🟢 Adopted"),
        ("Immersion Cooling", 2026, 2029, "Cooling", "🟠 Evaluating"),
        ("Digital Twin (Facility)", 2026, 2029, "Operations", "🟠 Evaluating"),
        ("Software-Defined Power", 2025, 2028, "Infrastructure", "🟡 Piloting"),
        ("Quantum-Safe Cryptography", 2026, 2030, "Security", "🔵 Future"),
        ("Fuel Cell Backup (H2)", 2027, 2030, "Infrastructure", "🔵 Future"),
        ("Optical Compute Interconnects", 2028, 2030, "Networking", "🔵 Future"),
    ]

    df_tl = pd.DataFrame(timeline_data, columns=["Technology", "Start", "End", "Quadrant", "Status"])

    color_map = {
        "Infrastructure": "#00c9a7",
        "Cooling": "#58a6ff",
        "Networking": "#d29922",
        "Operations": "#3fb950",
        "Security": "#f85149"
    }

    fig_gantt = px.timeline(
        df_tl,
        x_start="Start", x_end="End", y="Technology",
        color="Quadrant",
        color_discrete_map=color_map,
        hover_data=["Status"]
    )

    # Convert years to proper dates for px.timeline
    df_tl2 = df_tl.copy()
    df_tl2["Start"] = pd.to_datetime(df_tl2["Start"].astype(str) + "-01-01")
    df_tl2["End"]   = pd.to_datetime(df_tl2["End"].astype(str) + "-12-31")

    fig_gantt2 = px.timeline(
        df_tl2, x_start="Start", x_end="End", y="Technology",
        color="Quadrant", color_discrete_map=color_map,
        hover_data=["Status"]
    )
    today_ts = pd.Timestamp("2026-04-22").timestamp() * 1000
    fig_gantt2.add_vline(
        x=today_ts, line_color="#00c9a7", line_dash="dash",
        annotation_text="Today (Apr 2026)", annotation_font_color="#00c9a7"
    )
    fig_gantt2.update_yaxes(categoryorder="total ascending")
    fig_gantt2.update_layout(
        paper_bgcolor="#0d1117", plot_bgcolor="#161b22",
        font_color="#8b949e", height=480,
        xaxis=dict(gridcolor="#1f2d3d", title=""),
        yaxis=dict(gridcolor="#1f2d3d", title=""),
        legend=dict(bgcolor="#161b22", bordercolor="#1f2d3d"),
        margin=dict(t=20, b=20)
    )
    st.plotly_chart(fig_gantt2, use_container_width=True)

    st.markdown("#### Technology Impact Score vs Adoption Readiness")
    readiness = {
        "AI Accelerators (GPU/TPU)": 95, "400G / 800G Ethernet": 88,
        "Liquid Cooling (Direct)": 85, "NVMe over Fabric (NVMe-oF)": 82,
        "Free Cooling (Adiabatic)": 78, "AI-Driven DCIM": 70,
        "Immersion Cooling": 55, "Digital Twin (Facility)": 52,
        "Software-Defined Power (SDP)": 60, "Quantum-Safe Cryptography": 40,
        "Fuel Cell Backup (H2)": 35, "Optical Compute Interconnects": 25,
    }
    df_matrix = df_tech.copy()
    df_matrix["Readiness"] = df_matrix["Technology"].map(readiness)
    df_matrix = df_matrix.dropna(subset=["Readiness"])

    fig_matrix = px.scatter(
        df_matrix, x="Readiness", y="Impact",
        color="Quadrant", color_discrete_map=color_map,
        text="Technology", size="Impact",
        hover_data=["Ring", "Description"],
        title="Impact vs Readiness Matrix"
    )
    fig_matrix.update_traces(textposition="top center", textfont_size=8)
    fig_matrix.add_hline(y=70, line_dash="dash", line_color="#1f2d3d")
    fig_matrix.add_vline(x=65, line_dash="dash", line_color="#1f2d3d")
    fig_matrix.add_annotation(x=85, y=88, text="Invest Now", font_color="#00c9a7", showarrow=False)
    fig_matrix.add_annotation(x=35, y=88, text="Strategic Bet", font_color="#d29922", showarrow=False)
    fig_matrix.add_annotation(x=35, y=45, text="Watch", font_color="#8b949e", showarrow=False)
    fig_matrix.update_layout(
        paper_bgcolor="#0d1117", plot_bgcolor="#161b22",
        font_color="#8b949e", height=440,
        xaxis=dict(gridcolor="#1f2d3d", title="Readiness / Maturity %"),
        yaxis=dict(gridcolor="#1f2d3d", title="Strategic Impact Score"),
        legend=dict(bgcolor="#161b22"),
        margin=dict(t=50, b=20)
    )
    st.plotly_chart(fig_matrix, use_container_width=True)

# ── TAB 3: Strategic Recommendations ─────────────────────────────────────────
with tab3:
    st.markdown("#### Strategic Technology Recommendations for Nexus Data Corp")

    recs = [
        {
            "priority": "🔴 Immediate (2026)",
            "title": "Deploy GPU-Ready Rack Infrastructure",
            "detail": "Configure rows H–J for 30kW+ per rack with direct liquid cooling manifolds. AI demand from Yucatán government and fintech clients is already materializing.",
            "investment": "~$MXN 18M",
            "roi": "18 months"
        },
        {
            "priority": "🟡 Short-term (2026–2027)",
            "title": "Expand Free Cooling — Adiabatic System Phase 2",
            "detail": "Leverage Yucatán's October–April dry season (avg RH 45%). Expand adiabatic cooling to zones A–F, reducing chiller dependence and targeting PUE 1.35.",
            "investment": "~$MXN 8M",
            "roi": "24 months (energy savings)"
        },
        {
            "priority": "🟡 Short-term (2026–2027)",
            "title": "Implement AI-Driven DCIM Platform",
            "detail": "Deploy Sunbird or Nlyte DCIM with ML anomaly detection. Predictive maintenance reduces MTTR target to <30 min and catches cooling failures before incidents.",
            "investment": "~$MXN 3.5M",
            "roi": "30 months"
        },
        {
            "priority": "🟢 Medium-term (2027–2028)",
            "title": "Digital Twin — Full Facility Model",
            "detail": "Build a real-time 3D digital twin of the Mérida facility for capacity planning, airflow simulation, and client provisioning demos. Competitive differentiator vs. smaller colo players.",
            "investment": "~$MXN 5M",
            "roi": "Strategic / Qualitative"
        },
        {
            "priority": "🔵 Long-term (2028–2030)",
            "title": "Quantum-Safe Cryptography Readiness",
            "detail": "Begin inventory of cryptographic assets and plan migration to NIST PQC standards (CRYSTALS-Kyber). Government and financial clients will require compliance by 2030.",
            "investment": "~$MXN 2M (planning phase)",
            "roi": "Compliance / Risk reduction"
        },
    ]

    for rec in recs:
        with st.expander(f"{rec['priority']} — {rec['title']}"):
            c1, c2 = st.columns([3, 1])
            c1.markdown(rec["detail"])
            c2.metric("Est. Investment", rec["investment"])
            c2.metric("ROI Horizon", rec["roi"])

    st.markdown("---")
    st.markdown("#### Technology Spend Allocation — Recommended 2026 Budget")

    spend = pd.DataFrame({
        "Category": ["GPU/AI Infrastructure", "Cooling Upgrades", "DCIM / Observability",
                     "Security (PQC + Physical)", "Networking (400G)", "R&D / Emerging Tech"],
        "Budget % (Recommended)": [35, 25, 12, 10, 12, 6]
    })
    fig_spend = px.pie(spend, values="Budget % (Recommended)", names="Category", hole=0.45,
                       color_discrete_sequence=["#00c9a7","#58a6ff","#3fb950","#f85149","#d29922","#8b949e"])
    fig_spend.update_layout(paper_bgcolor="#0d1117", font_color="#e6edf3",
                            height=340, margin=dict(t=20, b=20))
    st.plotly_chart(fig_spend, use_container_width=True)

    st.markdown("---")
    st.markdown("""
    #### Key Takeaways for Nexus Data Corp
    
    1. **AI is the primary demand driver** — GPU colocation is the highest-margin growth segment in 2026–2028.
    2. **Cooling innovation is existential** — Yucatán heat makes liquid cooling investment non-negotiable for next-gen workloads.
    3. **Mérida's window is now** — Low absorption (42%) and no Tier III competition creates a 2–3 year first-mover advantage.
    4. **Government + fintech = stable base** — These sectors prioritize data sovereignty, making in-country colo preferable to public cloud.
    5. **Security compliance is table stakes** — Quantum-safe planning must begin now to avoid reactive compliance costs post-2028.
    """)
    st.markdown('<p style="font-size:0.72rem; color:#3d5a6e; font-style:italic;">Sources: Gartner Hype Cycle for Data Center Technologies 2024 · NIST PQC Standards (FIPS 203, 204, 205) · Uptime Institute 2024 · IDC Future of Infrastructure 2025.</p>', unsafe_allow_html=True)

st.markdown("---")
st.caption("Technology Radar methodology adapted from ThoughtWorks Technology Radar. Data Center trends: Gartner, Uptime Institute, IDC 2024–2025.")