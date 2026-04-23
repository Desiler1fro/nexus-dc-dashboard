import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px

st.set_page_config(page_title="Energy · Nexus", page_icon="⚡", layout="wide")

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
    .stSlider label { color: #00c9a7 !important; }
</style>
""", unsafe_allow_html=True)

st.markdown("## ⚡ Energy Management")
st.markdown("**Nexus Data Corp · Mérida, Yucatán · 8 MW Installed Capacity**")
st.markdown("---")

# ── KPIs ─────────────────────────────────────────────────────────────────────
c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Current PUE", "1.44", "-0.03 YoY", help="Power Usage Effectiveness. Lower = more efficient.")
c2.metric("IT Load", "5.12 MW", "+0.4 MW vs Q1 2025")
c3.metric("Total Facility Power", "7.37 MW", "")
c4.metric("Monthly Energy Cost", "$MXN 2.1M", "+4% inflation adj.")
c5.metric("Renewable Mix", "28%", "+8% — CFE solar contract")

st.markdown("---")

tab1, tab2, tab3 = st.tabs(["📈 PUE Trends", "🔋 Energy Consumption", "🧮 PUE Calculator"])

months = ["May'25", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec", "Jan'26", "Feb", "Mar", "Apr"]

# ── TAB 1: PUE Trends ────────────────────────────────────────────────────────
with tab1:
    pue_vals  = [1.52, 1.55, 1.58, 1.61, 1.56, 1.50, 1.47, 1.46, 1.45, 1.44, 1.44, 1.44]
    # Aug spike due to Yucatan heat season
    industry_avg = [1.58] * 12
    hyperscaler  = [1.20] * 12

    fig_pue = go.Figure()
    fig_pue.add_trace(go.Scatter(
        x=months, y=pue_vals, name="Nexus PUE",
        mode="lines+markers",
        line=dict(color="#00c9a7", width=2.5),
        marker=dict(size=7, color="#00c9a7"),
        fill="tozeroy", fillcolor="rgba(0,201,167,0.05)"
    ))
    fig_pue.add_trace(go.Scatter(
        x=months, y=industry_avg, name="Industry Avg (Latam)",
        mode="lines", line=dict(color="#d29922", width=1.5, dash="dot")
    ))
    fig_pue.add_trace(go.Scatter(
        x=months, y=hyperscaler, name="Hyperscaler Benchmark",
        mode="lines", line=dict(color="#3fb950", width=1.5, dash="dash")
    ))
    fig_pue.update_layout(
        paper_bgcolor="#0d1117", plot_bgcolor="#161b22",
        font_color="#8b949e", height=360,
        xaxis=dict(gridcolor="#1f2d3d"),
        yaxis=dict(gridcolor="#1f2d3d", range=[1.10, 1.75],
                   title="PUE", title_font_color="#00c9a7"),
        legend=dict(bgcolor="#161b22", bordercolor="#1f2d3d"),
        margin=dict(t=20, b=20)
    )
    st.plotly_chart(fig_pue, use_container_width=True)

    st.info("📍 **August spike** explained by Yucatán's peak heat season (avg 38°C ambient) — increased cooling load is expected. CFE solar contract signed Oct 2025 driving improvement Q4 onwards.")

    col_t, col_b = st.columns(2)
    with col_t:
        st.markdown("#### PUE Benchmark Comparison")
        bench = pd.DataFrame({
            "Category": ["Hyperscalers (Google, AWS)", "Industry Best Practice", "Latam Average", "Nexus Apr 2026", "Nexus Target 2027"],
            "PUE": [1.20, 1.30, 1.58, 1.44, 1.35],
            "Notes": ["Liquid cooling, custom hardware", "ASHRAE A2 guidelines", "Uptime Institute 2024", "Current — adiabatic cooling", "Planned free-cooling expansion"]
        })
        st.dataframe(bench, hide_index=True, use_container_width=True)

    with col_b:
        st.markdown("#### PUE Components Breakdown")
        components = pd.DataFrame({
            "System": ["Cooling (CRAC + Chiller)", "UPS Losses", "Lighting + Misc", "IT Load (efficient)"],
            "MW": [1.42, 0.52, 0.31, 5.12],
            "% of Total": [19.3, 7.1, 4.2, 69.5]
        })
        fig_donut = px.pie(
            components, values="MW", names="System", hole=0.55,
            color_discrete_sequence=["#f85149", "#d29922", "#58a6ff", "#00c9a7"]
        )
        fig_donut.update_layout(
            paper_bgcolor="#0d1117", font_color="#e6edf3",
            height=260, margin=dict(t=10, b=10)
        )
        st.plotly_chart(fig_donut, use_container_width=True)

# ── TAB 2: Energy Consumption ────────────────────────────────────────────────
with tab2:
    kwh_it     = [3450, 3520, 3600, 3680, 3610, 3540, 3480, 3500, 3520, 3560, 3590, 3620]
    kwh_total  = [5244, 5456, 5688, 5925, 5632, 5310, 5125, 5110, 5104, 5126, 5169, 5213]
    kwh_renew  = [800,  900,  900,  900,  900, 1200, 1300, 1350, 1400, 1430, 1460, 1490]

    fig_cons = go.Figure()
    fig_cons.add_trace(go.Bar(
        x=months, y=kwh_it, name="IT Load (MWh)",
        marker_color="#00c9a7", opacity=0.9
    ))
    fig_cons.add_trace(go.Bar(
        x=months, y=[t - i for t, i in zip(kwh_total, kwh_it)],
        name="Overhead (Cooling + UPS + Misc)",
        marker_color="#1f4e6e", opacity=0.9
    ))
    fig_cons.add_trace(go.Scatter(
        x=months, y=kwh_renew, name="Renewable Energy (MWh)",
        mode="lines+markers", line=dict(color="#3fb950", width=2, dash="dot"),
        marker=dict(size=6)
    ))
    fig_cons.update_layout(
        barmode="stack",
        paper_bgcolor="#0d1117", plot_bgcolor="#161b22",
        font_color="#8b949e", height=380,
        xaxis=dict(gridcolor="#1f2d3d"),
        yaxis=dict(gridcolor="#1f2d3d", title="MWh", title_font_color="#00c9a7"),
        legend=dict(bgcolor="#161b22", bordercolor="#1f2d3d"),
        margin=dict(t=20, b=20)
    )
    st.plotly_chart(fig_cons, use_container_width=True)

    col_e1, col_e2 = st.columns(2)
    with col_e1:
        cost_mxn = [p * 2.85 for p in kwh_total]  # ~2.85 MXN/kWh CFE commercial tariff
        fig_cost = px.area(
            x=months, y=cost_mxn,
            labels={"x": "Month", "y": "Cost (MXN × 1000)"},
            title="Monthly Energy Cost (MXN thousands)"
        )
        fig_cost.update_traces(line_color="#d29922", fillcolor="rgba(210,153,34,0.1)")
        fig_cost.update_layout(
            paper_bgcolor="#0d1117", plot_bgcolor="#161b22",
            font_color="#8b949e", height=280,
            xaxis=dict(gridcolor="#1f2d3d"),
            yaxis=dict(gridcolor="#1f2d3d"),
            margin=dict(t=40, b=20)
        )
        st.plotly_chart(fig_cost, use_container_width=True)

    with col_e2:
        st.markdown("#### Energy Efficiency Initiatives")
        initiatives = pd.DataFrame({
            "Initiative": [
                "Adiabatic cooling system",
                "CFE solar contract (1.2 MW)",
                "Hot/cold aisle containment",
                "LED lighting replacement",
                "Variable speed drives (fans)",
                "Free-cooling expansion (2027)"
            ],
            "Status": ["✅ Active", "✅ Active", "✅ Active", "✅ Active", "🔄 In Progress", "📅 Planned"],
            "PUE Impact": ["-0.08", "-0.04 (indirect)", "-0.06", "-0.01", "-0.03", "-0.09 (est)"]
        })
        st.dataframe(initiatives, hide_index=True, use_container_width=True, height=240)

# ── TAB 3: PUE Calculator ────────────────────────────────────────────────────
with tab3:
    st.markdown("#### 🧮 Interactive PUE Calculator")
    st.markdown("Adjust the facility parameters to model different PUE scenarios for Nexus Mérida.")

    col_in, col_out = st.columns([1, 1])

    with col_in:
        it_load_mw   = st.slider("IT Load (MW)", 1.0, 8.0, 5.12, 0.01)
        cooling_pct  = st.slider("Cooling overhead (% of IT load)", 10, 60, 28, 1)
        ups_loss_pct = st.slider("UPS losses (% of IT load)", 2, 15, 10, 1)
        lighting_kw  = st.slider("Lighting & Misc (kW)", 50, 500, 310, 10)
        renewable_pct= st.slider("Renewable energy mix (%)", 0, 100, 28, 1)

        cooling_mw  = it_load_mw * cooling_pct / 100
        ups_mw      = it_load_mw * ups_loss_pct / 100
        lighting_mw = lighting_kw / 1000
        total_mw    = it_load_mw + cooling_mw + ups_mw + lighting_mw
        pue_calc    = total_mw / it_load_mw
        carbon_kg   = total_mw * 24 * 30 * (1 - renewable_pct/100) * 0.527  # CFE emission factor kg CO2/kWh

    with col_out:
        st.markdown("#### Results")
        r1, r2 = st.columns(2)
        r1.metric("Calculated PUE", f"{pue_calc:.3f}",
                  f"{'▼' if pue_calc < 1.44 else '▲'} {abs(pue_calc - 1.44):.3f} vs current")
        r2.metric("Total Facility Power", f"{total_mw:.2f} MW")

        r3, r4 = st.columns(2)
        r3.metric("Monthly Energy (MWh)", f"{total_mw * 24 * 30:.0f}")
        r4.metric("Monthly CO₂ (tonnes)", f"{carbon_kg/1000:.1f}")

        # PUE rating
        if pue_calc < 1.2:
            rating, color = "🟢 World Class (Hyperscaler)", "#3fb950"
        elif pue_calc < 1.4:
            rating, color = "🟢 Excellent", "#3fb950"
        elif pue_calc < 1.5:
            rating, color = "🟡 Good", "#d29922"
        elif pue_calc < 1.7:
            rating, color = "🟠 Average (Latam)", "#d29922"
        else:
            rating, color = "🔴 Below Standard", "#f85149"

        st.markdown(f"**Efficiency Rating:** <span style='color:{color}'>{rating}</span>", unsafe_allow_html=True)

        # Waterfall chart
        fig_wf = go.Figure(go.Waterfall(
            name="Power breakdown",
            orientation="v",
            measure=["absolute", "relative", "relative", "relative", "total"],
            x=["IT Load", "Cooling", "UPS Losses", "Lighting/Misc", "Total Facility"],
            y=[it_load_mw, cooling_mw, ups_mw, lighting_mw, 0],
            connector={"line": {"color": "#1f2d3d"}},
            decreasing={"marker": {"color": "#f85149"}},
            increasing={"marker": {"color": "#00c9a7"}},
            totals={"marker": {"color": "#58a6ff"}}
        ))
        fig_wf.update_layout(
            paper_bgcolor="#0d1117", plot_bgcolor="#161b22",
            font_color="#8b949e", height=300,
            yaxis=dict(title="MW", gridcolor="#1f2d3d"),
            xaxis=dict(gridcolor="#1f2d3d"),
            margin=dict(t=20, b=20), showlegend=False
        )
        st.plotly_chart(fig_wf, use_container_width=True)

st.markdown("---")
st.caption("CFE emission factor: 0.527 kg CO₂/kWh (SENER 2023). PUE benchmarks: Uptime Institute Global Data Center Survey 2024.")