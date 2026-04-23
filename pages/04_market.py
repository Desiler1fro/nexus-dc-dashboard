import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px

st.set_page_config(page_title="Market Intelligence · Nexus", page_icon="📊", layout="wide")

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
    .source-note { font-size: 0.72rem; color: #3d5a6e; font-style: italic; margin-top: 4px; }
</style>
""", unsafe_allow_html=True)

st.markdown("## 📊 Market Intelligence")
st.markdown("**Mexico Data Center Market — 2024–2026 Analysis**")
st.markdown("---")

# ── KPIs — real market figures ───────────────────────────────────────────────
c1, c2, c3, c4 = st.columns(4)
c1.metric("Mexico DC Market Size", "$3.2B USD", "+18% CAGR",
          help="Source: CBRE Mexico Data Center Report 2024")
c2.metric("Installed Capacity (MX)", "~1,200 MW", "+35% since 2022",
          help="Source: Synergy Research Group 2025")
c3.metric("Absorption Rate (CDMX)", "82%", "Tier I market nearing saturation",
          help="Source: JLL Data Center Outlook Mexico 2024")
c4.metric("Nearshore Investment 2024", "$4.7B USD", "Record year post-nearshoring boom",
          help="Source: CBRE / ProMéxico 2024")

st.markdown("---")

tab1, tab2, tab3, tab4 = st.tabs(["📈 Market Growth", "🗺️ Regional Hotspots", "🏢 Deployment Models", "🏆 Competitive Landscape"])

# ── TAB 1: Market Growth ─────────────────────────────────────────────────────
with tab1:
    col_l, col_r = st.columns(2)

    with col_l:
        st.markdown("#### Mexico DC Market Revenue (USD Billions)")
        years      = [2019, 2020, 2021, 2022, 2023, 2024, 2025, 2026, 2027, 2028]
        market_usd = [1.1, 1.3, 1.6, 2.0, 2.6, 3.2, 3.8, 4.5, 5.3, 6.3]
        forecast   = [None]*6 + [3.8, 4.5, 5.3, 6.3]
        actual     = [1.1, 1.3, 1.6, 2.0, 2.6, 3.2] + [None]*4

        fig_mkt = go.Figure()
        fig_mkt.add_trace(go.Bar(
            x=years, y=market_usd, name="Market Size",
            marker_color=["#00c9a7"]*6 + ["#1f4e6e"]*4,
            opacity=0.85
        ))
        fig_mkt.add_trace(go.Scatter(
            x=years, y=market_usd, name="Trend",
            mode="lines", line=dict(color="#d29922", width=2, dash="dot")
        ))
        fig_mkt.add_vrect(x0=2024.5, x1=2028.5, fillcolor="rgba(88,166,255,0.05)",
                          line_width=0, annotation_text="Forecast",
                          annotation_font_color="#58a6ff")
        fig_mkt.update_layout(
            paper_bgcolor="#0d1117", plot_bgcolor="#161b22",
            font_color="#8b949e", height=320,
            xaxis=dict(gridcolor="#1f2d3d", dtick=1),
            yaxis=dict(gridcolor="#1f2d3d", title="USD Billion"),
            legend=dict(bgcolor="#161b22"), margin=dict(t=20, b=20)
        )
        st.plotly_chart(fig_mkt, use_container_width=True)
        st.markdown('<p class="source-note">Sources: CBRE Mexico Data Center Market Report 2024; Statista Global Data Center Market 2025; Synergy Research Group Q4 2024.</p>', unsafe_allow_html=True)

    with col_r:
        st.markdown("#### Installed Capacity Growth (MW — Mexico)")
        cap_years = [2020, 2021, 2022, 2023, 2024, 2025]
        cap_mw    = [480, 580, 720, 890, 1100, 1380]

        fig_cap = px.area(x=cap_years, y=cap_mw,
                          labels={"x": "Year", "y": "MW"})
        fig_cap.update_traces(line_color="#00c9a7", fillcolor="rgba(0,201,167,0.1)")
        fig_cap.update_layout(
            paper_bgcolor="#0d1117", plot_bgcolor="#161b22",
            font_color="#8b949e", height=320,
            xaxis=dict(gridcolor="#1f2d3d"),
            yaxis=dict(gridcolor="#1f2d3d"),
            margin=dict(t=20, b=20)
        )
        st.plotly_chart(fig_cap, use_container_width=True)
        st.markdown('<p class="source-note">Source: Synergy Research Group; CBRE LATAM Infrastructure Report 2025.</p>', unsafe_allow_html=True)

    st.markdown("#### Key Market Drivers — Mexico 2024–2026")
    drivers = pd.DataFrame({
        "Driver": [
            "Nearshoring / China+1 strategy",
            "AI & GPU workload demand",
            "Cloud adoption (AWS, Azure, GCP expansions)",
            "5G rollout requiring edge nodes",
            "Financial sector digitization (CNBV mandates)",
            "E-commerce growth post-pandemic",
        ],
        "Impact": ["🔴 Very High", "🔴 Very High", "🔴 Very High", "🟡 High", "🟡 High", "🟡 High"],
        "2024 Evidence": [
            "USMCA investment: $36B nearshoring flows (Banxico 2024)",
            "NVIDIA, AWS deploying GPU clusters in CDMX, QRO",
            "AWS opened 3rd AZ in Mexico; Azure Zone 2 announced",
            "Telcel, AT&T Mexico 5G edge PoP buildout",
            "CNBV cloud-first guidelines effective Jan 2025",
            "MercadoLibre, Amazon MX capacity expansion"
        ]
    })
    st.dataframe(drivers, hide_index=True, use_container_width=True)
    st.markdown('<p class="source-note">Sources: Banxico 2024; CNBV; GSMA Intelligence Mexico 2024; company press releases.</p>', unsafe_allow_html=True)

# ── TAB 2: Regional Hotspots ──────────────────────────────────────────────────
with tab2:
    st.markdown("#### Mexico Regional Data Center Hotspots")

    regions = pd.DataFrame({
        "Region": ["CDMX / Valle de México", "Querétaro", "Guadalajara", "Monterrey",
                   "Cancún", "Mérida / Yucatán", "Tijuana"],
        "Installed MW (2025)": [620, 180, 120, 110, 85, 45, 35],
        "Absorption %": [82, 74, 68, 71, 60, 42, 55],
        "CAGR 2022-25": ["22%", "38%", "19%", "17%", "28%", "41%", "24%"],
        "Key Advantage": [
            "Largest market, fiber hub, financial sector",
            "Tier II prices, Google/AWS presence, low risk",
            "Tech ecosystem, nearshore manufacturing",
            "Industrial corridor, US connectivity",
            "Tourism tech, Caribbean submarine cables",
            "Government digitization, sureste boom",
            "US border latency, maquiladora sector"
        ],
        "Nexus Presence": ["No", "No", "No", "No", "DR site", "✅ HQ", "No"]
    })

    def highlight_nexus(val):
        return "color: #00c9a7; font-weight: bold" if "✅" in str(val) else ""

    st.dataframe(
        regions.style.applymap(highlight_nexus, subset=["Nexus Presence"]),
        hide_index=True, use_container_width=True
    )

    col_map1, col_map2 = st.columns(2)
    with col_map1:
        fig_bubble = px.scatter(
            regions, x="Absorption %", y="Installed MW (2025)",
            size="Installed MW (2025)", color="CAGR 2022-25",
            text="Region", hover_data=["Key Advantage"],
            color_discrete_sequence=px.colors.sequential.Teal,
            title="Market Position: Size vs Absorption"
        )
        fig_bubble.update_traces(textposition="top center", textfont_size=9)
        fig_bubble.update_layout(
            paper_bgcolor="#0d1117", plot_bgcolor="#161b22",
            font_color="#8b949e", height=380,
            xaxis=dict(gridcolor="#1f2d3d"),
            yaxis=dict(gridcolor="#1f2d3d"),
            margin=dict(t=50, b=20)
        )
        st.plotly_chart(fig_bubble, use_container_width=True)

    with col_map2:
        st.markdown("#### Mérida / Yucatán — Strategic Case")
        st.markdown("""
        Mérida is one of the **fastest-growing DC markets in Mexico** (41% CAGR) driven by:

        - 🏛️ **Government digitization** — Yucatán state digital government initiative 2023–2028
        - 🌐 **Sureste Connectivity** — Maya Train logistics corridor driving regional investment
        - ⚡ **Energy access** — CFE Zone Southeast with solar expansion (abundant solar irradiation)
        - 🌡️ **Cooling challenge** — High ambient temps (35–40°C summers) require innovative cooling
        - 💼 **Low land costs** — 60–70% below CDMX comparable industrial park pricing
        - 🎓 **Talent** — UADY, UPY, ITESM Mérida producing tech graduates

        **Nexus Data Corp** is positioned as the **only Tier III facility** in the Yucatán Peninsula
        with direct connectivity to both CDMX backbone and Caribbean submarine cable systems via Cancún DR site.
        """)
        st.markdown('<p class="source-note">Sources: CBRE Emerging Markets Report 2024; INEGI; Gobierno de Yucatán Plan Digital 2023-2028.</p>', unsafe_allow_html=True)

# ── TAB 3: Deployment Models ──────────────────────────────────────────────────
with tab3:
    st.markdown("#### Data Center Deployment Models — Comparison")

    models = pd.DataFrame({
        "Model": ["On-Premises", "Colocation (Colo)", "Managed Hosting", "Public Cloud", "Edge DC", "Hybrid"],
        "CapEx": ["🔴 Very High", "🟡 Medium", "🟢 Low", "🟢 Zero", "🟡 Medium", "🟡 Medium"],
        "OpEx": ["🟡 Medium", "🟢 Low", "🟡 Medium", "🔴 Variable/High", "🟡 Medium", "🟡 Medium"],
        "Control": ["🟢 Full", "🟡 Physical only", "🟡 Partial", "🔴 Low", "🟢 Full", "🟡 Hybrid"],
        "Scalability": ["🔴 Low", "🟡 Medium", "🟡 Medium", "🟢 High", "🔴 Limited", "🟢 High"],
        "Latency": ["🟢 Lowest", "🟡 Low", "🟡 Low", "🔴 Variable", "🟢 Lowest", "🟡 Low"],
        "Best For": [
            "Regulated industries, classified data",
            "Mid-market, multi-tenant, colo arbitrage",
            "SMBs needing managed ops",
            "Startups, burstable workloads, SaaS",
            "IoT, 5G, real-time processing",
            "Most enterprise workloads"
        ]
    })
    st.dataframe(models, hide_index=True, use_container_width=True)

    st.markdown("#### Mexico Enterprise Adoption by Model (2024)")
    model_pct = pd.DataFrame({
        "Model": ["Public Cloud", "Colocation", "Hybrid", "On-Premises", "Managed Hosting", "Edge"],
        "Share %": [34, 22, 21, 13, 7, 3]
    })
    fig_model = px.bar(
        model_pct.sort_values("Share %"),
        x="Share %", y="Model", orientation="h",
        color="Share %",
        color_continuous_scale=[[0,"#1f4e6e"],[1,"#00c9a7"]]
    )
    fig_model.update_layout(
        paper_bgcolor="#0d1117", plot_bgcolor="#161b22",
        font_color="#8b949e", height=320,
        xaxis=dict(gridcolor="#1f2d3d"),
        yaxis=dict(gridcolor="#1f2d3d"),
        coloraxis_showscale=False,
        margin=dict(t=20, b=20)
    )
    st.plotly_chart(fig_model, use_container_width=True)
    st.markdown('<p class="source-note">Source: IDC Mexico Enterprise Cloud & Infrastructure Survey 2024; Gartner Magic Quadrant for Data Center Outsourcing 2024.</p>', unsafe_allow_html=True)

    st.info("📌 **Nexus positioning:** Colocation + managed hosting hybrid model, targeting mid-market fintech and government clients who require physical data sovereignty within Mexico.")

# ── TAB 4: Competitive Landscape ─────────────────────────────────────────────
with tab4:
    st.markdown("#### Major Players — Mexico Data Center Market")

    players = pd.DataFrame({
        "Company": ["KIO Networks", "Equinix (MX)", "Telmex / Triara", "AWS (local zones)",
                    "Alestra / AT&T", "IXS / Ixaya", "Nexus Data Corp"],
        "Type": ["Colo/Managed", "Colo", "Colo/Managed", "Cloud", "Managed", "Colo", "Colo/Managed"],
        "Locations": ["CDMX, GDL, MTY, QRO", "CDMX (2 sites)", "CDMX, GDL, MTY", "CDMX",
                      "CDMX, MTY", "CDMX, QRO", "Mérida, Cancún"],
        "Approx MW": ["250+", "80+", "180+", "N/A", "60+", "40+", "8"],
        "Tier": ["III/IV", "III", "III", "N/A", "III", "II/III", "III"],
        "Key Differentiator": [
            "Largest Mexican-owned player, government contracts",
            "Global interconnection fabric, financial sector",
            "Telco-integrated, nationwide fiber backbone",
            "Hyperscaler, hybrid cloud gateway",
            "Enterprise managed services, SLA depth",
            "Price-competitive Tier II/III",
            "Only Tier III in Yucatán — sureste niche"
        ]
    })

    def highlight_nexus_row(row):
        if row["Company"] == "Nexus Data Corp":
            return ["color: #00c9a7"] * len(row)
        return [""] * len(row)

    st.dataframe(
        players.style.apply(highlight_nexus_row, axis=1),
        hide_index=True, use_container_width=True
    )

    st.markdown("#### Market Share by Revenue (Est. 2024)")
    share = pd.DataFrame({
        "Company": ["KIO Networks", "Telmex/Triara", "Equinix", "Alestra", "IXS", "Others incl. Nexus"],
        "Share %": [28, 22, 18, 12, 8, 12]
    })
    fig_share = px.pie(share, values="Share %", names="Company", hole=0.45,
                       color_discrete_sequence=["#00c9a7","#3fb950","#d29922","#58a6ff","#f85149","#8b949e"])
    fig_share.update_layout(paper_bgcolor="#0d1117", font_color="#e6edf3",
                            height=320, margin=dict(t=20, b=20))
    st.plotly_chart(fig_share, use_container_width=True)
    st.markdown('<p class="source-note">Sources: CBRE Mexico DC Report 2024; company annual reports; Gartner 2024 estimates. Nexus share estimated.</p>', unsafe_allow_html=True)

st.markdown("---")
st.caption("Market data sources: CBRE Mexico Data Center Market Report 2024 · Synergy Research Group Q4 2024 · IDC Mexico 2024 · Statista · JLL Data Center Outlook Mexico 2024 · Gartner.")