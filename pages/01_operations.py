import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta
import random

st.set_page_config(page_title="Operations · Nexus", page_icon="🖥️", layout="wide")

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
    .status-ok { color: #3fb950; font-weight: 600; }
    .status-warn { color: #d29922; font-weight: 600; }
    .status-crit { color: #f85149; font-weight: 600; }
</style>
""", unsafe_allow_html=True)

st.markdown("## 🖥️ Operations Center")
st.markdown("**Nexus Data Corp · Mérida, Yucatán · Tier III Facility**")
st.markdown("---")

# ── KPI Row ──────────────────────────────────────────────────────────────────
c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Uptime (30d)", "99.97%", "▲ 0.02%")
c2.metric("Open Incidents", "2", "-3 vs last month")
c3.metric("MTTR", "47 min", "-8 min")
c4.metric("Active Servers", "1,248", "+34")
c5.metric("MAC Requests (Q1)", "38", "+5 vs Q4")

st.markdown("---")

tab1, tab2, tab3 = st.tabs(["📈 SLA Uptime", "🚨 Incident Log", "🔧 MAC Processes"])

# ── TAB 1: SLA Uptime Gauge + Historical ────────────────────────────────────
with tab1:
    col_gauge, col_hist = st.columns([1, 2])

    with col_gauge:
        st.markdown("#### Current SLA Status")
        fig_gauge = go.Figure(go.Indicator(
            mode="gauge+number+delta",
            value=99.97,
            delta={"reference": 99.95, "valueformat": ".3f"},
            number={"suffix": "%", "valueformat": ".3f"},
            title={"text": "30-Day Uptime", "font": {"color": "#e6edf3", "size": 14}},
            gauge={
                "axis": {"range": [99.0, 100.0], "tickcolor": "#8b949e",
                         "tickformat": ".2f", "tickfont": {"color": "#8b949e"}},
                "bar": {"color": "#00c9a7"},
                "bgcolor": "#161b22",
                "bordercolor": "#1f2d3d",
                "steps": [
                    {"range": [99.0, 99.9], "color": "#2d1b1b"},
                    {"range": [99.9, 99.99], "color": "#1b2d1b"},
                    {"range": [99.99, 100.0], "color": "#0d2d0d"},
                ],
                "threshold": {
                    "line": {"color": "#f85149", "width": 2},
                    "thickness": 0.75,
                    "value": 99.95
                }
            }
        ))
        fig_gauge.update_layout(
            paper_bgcolor="#0d1117", font_color="#e6edf3",
            height=280, margin=dict(t=40, b=10, l=20, r=20)
        )
        st.plotly_chart(fig_gauge, use_container_width=True)
        st.caption("🔴 Red line = contractual SLA floor (99.95%)")

        # SLA tiers table
        sla_data = {
            "Tier": ["Platinum", "Gold", "Standard"],
            "SLA": ["99.99%", "99.97%", "99.95%"],
            "Max Downtime/yr": ["52 min", "2.6 hr", "4.4 hr"],
            "Clients": [12, 28, 47]
        }
        st.markdown("#### SLA Tiers — Active Contracts")
        st.dataframe(pd.DataFrame(sla_data), hide_index=True, use_container_width=True)

    with col_hist:
        st.markdown("#### 12-Month Uptime History")
        months = ["May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec", "Jan", "Feb", "Mar", "Apr"]
        uptime_vals = [99.98, 99.99, 99.95, 99.91, 99.97, 99.99, 99.98, 99.96, 99.99, 99.97, 99.98, 99.97]

        fig_hist = go.Figure()
        fig_hist.add_trace(go.Scatter(
            x=months, y=uptime_vals, mode="lines+markers",
            line=dict(color="#00c9a7", width=2),
            marker=dict(color="#00c9a7", size=7),
            fill="tozeroy", fillcolor="rgba(0,201,167,0.07)",
            name="Uptime %"
        ))
        fig_hist.add_hline(
            y=99.95, line_dash="dash", line_color="#f85149",
            annotation_text="SLA Floor 99.95%",
            annotation_font_color="#f85149"
        )
        fig_hist.update_layout(
            paper_bgcolor="#0d1117", plot_bgcolor="#161b22",
            font_color="#8b949e", height=280,
            xaxis=dict(gridcolor="#1f2d3d"),
            yaxis=dict(gridcolor="#1f2d3d", range=[99.85, 100.01]),
            margin=dict(t=20, b=20, l=20, r=20),
            showlegend=False
        )
        st.plotly_chart(fig_hist, use_container_width=True)

        # Downtime events bar
        st.markdown("#### Unplanned Downtime per Month (minutes)")
        downtime = [1.0, 0.5, 2.6, 4.7, 1.5, 0.5, 1.0, 2.1, 0.5, 1.5, 1.0, 1.6]
        fig_dt = px.bar(
            x=months, y=downtime,
            color=downtime,
            color_continuous_scale=[[0, "#00c9a7"], [0.5, "#d29922"], [1, "#f85149"]],
            labels={"x": "Month", "y": "Minutes", "color": "Min"}
        )
        fig_dt.update_layout(
            paper_bgcolor="#0d1117", plot_bgcolor="#161b22",
            font_color="#8b949e", height=200,
            xaxis=dict(gridcolor="#1f2d3d"),
            yaxis=dict(gridcolor="#1f2d3d"),
            margin=dict(t=10, b=20, l=20, r=20),
            coloraxis_showscale=False
        )
        fig_dt.add_hline(y=4.38, line_dash="dash", line_color="#f85149",
                         annotation_text="SLA Max/mo", annotation_font_color="#f85149")
        st.plotly_chart(fig_dt, use_container_width=True)

# ── TAB 2: Incident Log ──────────────────────────────────────────────────────
with tab2:
    st.markdown("#### Incident Register — Last 12 Months")

    incidents = pd.DataFrame([
        {"ID": "INC-2025-041", "Date": "2025-08-14", "Severity": "P2", "Category": "Power",
         "Description": "UPS module B3 failed — partial load transfer to generator",
         "Duration (min)": 28, "Status": "Closed", "Root Cause": "Capacitor aging"},
        {"ID": "INC-2025-067", "Date": "2025-09-02", "Severity": "P3", "Category": "Cooling",
         "Description": "CRAC unit #7 high-temp alarm — row D aisle temp +3°C",
         "Duration (min)": 55, "Status": "Closed", "Root Cause": "Clogged air filter"},
        {"ID": "INC-2025-089", "Date": "2025-10-19", "Severity": "P1", "Category": "Network",
         "Description": "BGP session drop — ISP fiber cut (external)",
         "Duration (min)": 282, "Status": "Closed", "Root Cause": "Third-party fiber damage"},
        {"ID": "INC-2025-112", "Date": "2025-11-07", "Severity": "P3", "Category": "Security",
         "Description": "Tailgating attempt at server hall — badge reader false positive",
         "Duration (min)": 0, "Status": "Closed", "Root Cause": "Badge reader firmware bug"},
        {"ID": "INC-2025-134", "Date": "2025-12-21", "Severity": "P2", "Category": "Power",
         "Description": "PDU breaker trip — rack G14 overload",
         "Duration (min)": 12, "Status": "Closed", "Root Cause": "Client over-provisioning"},
        {"ID": "INC-2026-008", "Date": "2026-01-15", "Severity": "P3", "Category": "Cooling",
         "Description": "Chiller #2 efficiency drop — refrigerant leak detected",
         "Duration (min)": 0, "Status": "Closed", "Root Cause": "Valve seal wear"},
        {"ID": "INC-2026-021", "Date": "2026-02-28", "Severity": "P3", "Category": "Network",
         "Description": "DNS resolution latency spike — internal resolver overload",
         "Duration (min)": 18, "Status": "Closed", "Root Cause": "Resolver cache misconfiguration"},
        {"ID": "INC-2026-035", "Date": "2026-03-10", "Severity": "P2", "Category": "Power",
         "Description": "Generator auto-start test failure — solenoid fault",
         "Duration (min)": 0, "Status": "Closed", "Root Cause": "Solenoid corrosion"},
        {"ID": "INC-2026-044", "Date": "2026-04-01", "Severity": "P3", "Category": "Cooling",
         "Description": "Hot-aisle temp spike row F — blanking panel missing",
         "Duration (min)": 0, "Status": "Open", "Root Cause": "Under investigation"},
        {"ID": "INC-2026-048", "Date": "2026-04-18", "Severity": "P2", "Category": "Network",
         "Description": "Redundant uplink switchover — primary interface flap",
         "Duration (min)": 3, "Status": "Open", "Root Cause": "Under investigation"},
    ])

    # Filters
    f1, f2, f3 = st.columns(3)
    sev_filter = f1.multiselect("Severity", ["P1", "P2", "P3"], default=["P1", "P2", "P3"])
    cat_filter = f2.multiselect("Category", ["Power", "Cooling", "Network", "Security"],
                                default=["Power", "Cooling", "Network", "Security"])
    status_filter = f3.multiselect("Status", ["Open", "Closed"], default=["Open", "Closed"])

    filtered = incidents[
        incidents["Severity"].isin(sev_filter) &
        incidents["Category"].isin(cat_filter) &
        incidents["Status"].isin(status_filter)
    ]

    def color_severity(val):
        colors = {"P1": "color: #f85149", "P2": "color: #d29922", "P3": "color: #3fb950"}
        return colors.get(val, "")

    def color_status(val):
        return "color: #d29922" if val == "Open" else "color: #3fb950"

    st.dataframe(
        filtered.style
            .applymap(color_severity, subset=["Severity"])
            .applymap(color_status, subset=["Status"]),
        hide_index=True, use_container_width=True, height=340
    )

    col_pie, col_bar = st.columns(2)
    with col_pie:
        cat_counts = incidents["Category"].value_counts()
        fig_pie = px.pie(values=cat_counts.values, names=cat_counts.index,
                         color_discrete_sequence=["#00c9a7", "#3fb950", "#d29922", "#f85149"],
                         hole=0.5, title="Incidents by Category")
        fig_pie.update_layout(paper_bgcolor="#0d1117", font_color="#e6edf3",
                              height=260, margin=dict(t=40, b=10))
        st.plotly_chart(fig_pie, use_container_width=True)

    with col_bar:
        sev_counts = incidents["Severity"].value_counts().reindex(["P1", "P2", "P3"]).fillna(0)
        fig_sev = px.bar(x=sev_counts.index, y=sev_counts.values,
                         color=sev_counts.index,
                         color_discrete_map={"P1": "#f85149", "P2": "#d29922", "P3": "#3fb950"},
                         title="Incidents by Severity", labels={"x": "Severity", "y": "Count"})
        fig_sev.update_layout(paper_bgcolor="#0d1117", plot_bgcolor="#161b22",
                              font_color="#8b949e", height=260,
                              xaxis=dict(gridcolor="#1f2d3d"),
                              yaxis=dict(gridcolor="#1f2d3d"),
                              margin=dict(t=40, b=10), showlegend=False)
        st.plotly_chart(fig_sev, use_container_width=True)

# ── TAB 3: MAC Processes ─────────────────────────────────────────────────────
with tab3:
    st.markdown("#### MAC Process Register (Move · Add · Change)")
    st.caption("All physical changes to the Nexus Mérida facility require a MAC request.")

    mac_data = pd.DataFrame([
        {"MAC-ID": "MAC-2026-001", "Type": "Add", "Date": "2026-01-08",
         "Requestor": "TechNova SA", "Description": "Install 4 new servers — rack C09",
         "Approver": "Ops Manager", "Status": "Completed", "Downtime": "No"},
        {"MAC-ID": "MAC-2026-002", "Type": "Change", "Date": "2026-01-22",
         "Requestor": "BancaSur", "Description": "Upgrade network patch panel — row A",
         "Approver": "NOC Lead", "Status": "Completed", "Downtime": "No"},
        {"MAC-ID": "MAC-2026-003", "Type": "Move", "Date": "2026-02-05",
         "Requestor": "GovYuc", "Description": "Relocate 2U server from rack D12 to D14",
         "Approver": "Ops Manager", "Status": "Completed", "Downtime": "No"},
        {"MAC-ID": "MAC-2026-004", "Type": "Add", "Date": "2026-02-18",
         "Requestor": "FinTech360", "Description": "Deploy GPU cluster — 4 racks row H",
         "Approver": "CTO", "Status": "Completed", "Downtime": "No"},
        {"MAC-ID": "MAC-2026-005", "Type": "Change", "Date": "2026-03-03",
         "Requestor": "Nexus Ops", "Description": "Replace UPS module B3 (post-incident INC-2026-035)",
         "Approver": "Ops Manager", "Status": "Completed", "Downtime": "Scheduled 2hr"},
        {"MAC-ID": "MAC-2026-006", "Type": "Add", "Date": "2026-03-17",
         "Requestor": "EcomMx", "Description": "New 10GbE cross-connect — row E to ISP-2",
         "Approver": "NOC Lead", "Status": "Completed", "Downtime": "No"},
        {"MAC-ID": "MAC-2026-007", "Type": "Change", "Date": "2026-04-02",
         "Requestor": "Nexus Ops", "Description": "CRAC filter replacement — units 6, 7, 8",
         "Approver": "Facilities", "Status": "Completed", "Downtime": "No"},
        {"MAC-ID": "MAC-2026-008", "Type": "Add", "Date": "2026-04-14",
         "Requestor": "AIStartup MX", "Description": "Rack colocation × 6 — row J (new client)",
         "Approver": "CTO", "Status": "In Progress", "Downtime": "No"},
        {"MAC-ID": "MAC-2026-009", "Type": "Move", "Date": "2026-04-28",
         "Requestor": "BancaSur", "Description": "Migrate storage array — rack B04 to B06",
         "Approver": "Ops Manager", "Status": "Scheduled", "Downtime": "Scheduled 30min"},
        {"MAC-ID": "MAC-2026-010", "Type": "Change", "Date": "2026-05-05",
         "Requestor": "Nexus Ops", "Description": "Firmware update — core switches CS-01 & CS-02",
         "Approver": "NOC Lead", "Status": "Scheduled", "Downtime": "Scheduled 15min"},
    ])

    type_filter = st.multiselect("Filter by Type", ["Move", "Add", "Change"], default=["Move", "Add", "Change"])
    mac_filtered = mac_data[mac_data["Type"].isin(type_filter)]

    def color_mac_status(val):
        m = {"Completed": "color: #3fb950", "In Progress": "color: #d29922",
             "Scheduled": "color: #58a6ff"}
        return m.get(val, "")

    def color_mac_type(val):
        m = {"Add": "color: #00c9a7", "Change": "color: #d29922", "Move": "color: #58a6ff"}
        return m.get(val, "")

    st.dataframe(
        mac_filtered.style
            .applymap(color_mac_status, subset=["Status"])
            .applymap(color_mac_type, subset=["Type"]),
        hide_index=True, use_container_width=True, height=380
    )

    col_m1, col_m2, col_m3 = st.columns(3)
    col_m1.metric("Total MACs (2026)", len(mac_data))
    col_m2.metric("Completed", len(mac_data[mac_data["Status"] == "Completed"]))
    col_m3.metric("Scheduled Downtime Events", 3)

st.markdown("---")
st.caption("Data: Nexus Data Corp internal NOC system · Mérida facility · Updated April 2026")