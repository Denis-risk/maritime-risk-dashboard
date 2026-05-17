"""
Maritime Operational Risk Assessment Dashboard
"""

import streamlit as st
import plotly.graph_objects as go

# ---------------------------------------------------------------------------
# Page config
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="Maritime Risk Assessment",
    page_icon="⚓",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------------------------------------------------------------------------
# Custom styling
# ---------------------------------------------------------------------------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:ital,opsz,wght@0,9..40,400;0,9..40,500;0,9..40,600;0,9..40,700&family=JetBrains+Mono:wght@400;600&display=swap');

    .stApp {
        background: linear-gradient(165deg, #0a1628 0%, #0d2137 35%, #0f2847 70%, #0a1a2e 100%);
    }

    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #071018 0%, #0c1a2e 100%);
        border-right: 1px solid rgba(56, 189, 248, 0.12);
    }

    [data-testid="stSidebar"] .stMarkdown h1,
    [data-testid="stSidebar"] .stMarkdown h2,
    [data-testid="stSidebar"] .stMarkdown h3 {
        font-family: 'DM Sans', sans-serif !important;
        color: #e0f2fe !important;
    }

    .main-header {
        font-family: 'DM Sans', sans-serif;
        font-size: 2.4rem;
        font-weight: 700;
        background: linear-gradient(90deg, #38bdf8, #22d3ee, #67e8f9);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin-bottom: 0.15rem;
        letter-spacing: -0.02em;
    }

    .sub-header {
        font-family: 'DM Sans', sans-serif;
        color: #94a3b8;
        font-size: 1.05rem;
        margin-bottom: 1.75rem;
        font-weight: 400;
    }

    .metric-card {
        background: linear-gradient(145deg, rgba(15, 40, 71, 0.9), rgba(10, 30, 55, 0.85));
        border: 1px solid rgba(56, 189, 248, 0.2);
        border-radius: 16px;
        padding: 1.35rem 1.5rem;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.35), inset 0 1px 0 rgba(255,255,255,0.05);
        height: 100%;
    }

    .metric-label {
        font-family: 'DM Sans', sans-serif;
        color: #64748b;
        font-size: 0.8rem;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        margin-bottom: 0.35rem;
    }

    .metric-value {
        font-family: 'JetBrains Mono', monospace;
        font-size: 2.1rem;
        font-weight: 600;
    }

    .risk-low { color: #34d399; }
    .risk-moderate { color: #fbbf24; }
    .risk-high { color: #fb923c; }
    .risk-critical { color: #f87171; }

    .factor-pill {
        display: inline-block;
        padding: 0.35rem 0.75rem;
        border-radius: 999px;
        font-family: 'DM Sans', sans-serif;
        font-size: 0.78rem;
        font-weight: 500;
        margin: 0.15rem 0.2rem 0.15rem 0;
        border: 1px solid rgba(255,255,255,0.08);
    }

    .rec-card {
        background: rgba(12, 35, 60, 0.75);
        border-left: 3px solid #38bdf8;
        border-radius: 0 12px 12px 0;
        padding: 0.9rem 1.1rem;
        margin-bottom: 0.65rem;
        font-family: 'DM Sans', sans-serif;
        color: #cbd5e1;
        font-size: 0.92rem;
        line-height: 1.5;
    }

    .rec-card.priority-high {
        border-left-color: #f87171;
        background: rgba(60, 20, 25, 0.4);
    }

    .rec-card.priority-medium {
        border-left-color: #fbbf24;
    }

    .sidebar-section {
        font-family: 'DM Sans', sans-serif;
        color: #38bdf8;
        font-size: 0.72rem;
        text-transform: uppercase;
        letter-spacing: 0.12em;
        margin: 1.25rem 0 0.5rem 0;
        font-weight: 600;
    }

    div[data-testid="stMetricValue"] {
        font-family: 'JetBrains Mono', monospace;
    }

    .stSlider label {
        font-family: 'DM Sans', sans-serif !important;
        color: #e2e8f0 !important;
    }

    hr {
        border-color: rgba(56, 189, 248, 0.15) !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------------------
# Risk logic
# ---------------------------------------------------------------------------
WEIGHTS = {
    "weather": 0.30,
    "crew_fatigue": 0.25,
    "equipment": 0.25,
    "cargo": 0.20,
}


def compute_risk(weather: float, crew: float, equipment: float, cargo: float) -> float:
    return (
        weather * WEIGHTS["weather"]
        + crew * WEIGHTS["crew_fatigue"]
        + equipment * WEIGHTS["equipment"]
        + cargo * WEIGHTS["cargo"]
    )


def risk_level(score: float) -> tuple[str, str, str]:
    if score < 25:
        return "LOW", "risk-low", "#34d399"
    if score < 50:
        return "MODERATE", "risk-moderate", "#fbbf24"
    if score < 75:
        return "HIGH", "risk-high", "#fb923c"
    return "CRITICAL", "risk-critical", "#f87171"


def slider_hint(value: float) -> str:
    if value < 25:
        return "Favorable"
    if value < 50:
        return "Acceptable"
    if value < 75:
        return "Elevated"
    return "Severe"


def build_gauge(score: float, color: str) -> go.Figure:
    fig = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=score,
            number={
                "suffix": "%",
                "font": {"size": 42, "color": "#f1f5f9", "family": "JetBrains Mono"},
            },
            title={
                "text": "Operational Risk Index",
                "font": {"size": 16, "color": "#94a3b8", "family": "DM Sans"},
            },
            gauge={
                "axis": {
                    "range": [0, 100],
                    "tickwidth": 1,
                    "tickcolor": "#475569",
                    "tickfont": {"color": "#64748b", "size": 11},
                },
                "bar": {"color": color, "thickness": 0.28},
                "bgcolor": "rgba(15, 40, 71, 0.6)",
                "borderwidth": 0,
                "steps": [
                    {"range": [0, 25], "color": "rgba(52, 211, 153, 0.25)"},
                    {"range": [25, 50], "color": "rgba(251, 191, 36, 0.25)"},
                    {"range": [50, 75], "color": "rgba(251, 146, 60, 0.25)"},
                    {"range": [75, 100], "color": "rgba(248, 113, 113, 0.3)"},
                ],
                "threshold": {
                    "line": {"color": "#f1f5f9", "width": 3},
                    "thickness": 0.85,
                    "value": score,
                },
            },
        )
    )
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font={"family": "DM Sans"},
        height=340,
        margin=dict(l=30, r=30, t=50, b=20),
    )
    return fig


def build_factor_bar(factors: dict[str, float]) -> go.Figure:
    labels = list(factors.keys())
    values = list(factors.values())
    colors = [
        "#34d399" if v < 25 else "#fbbf24" if v < 50 else "#fb923c" if v < 75 else "#f87171"
        for v in values
    ]
    fig = go.Figure(
        go.Bar(
            x=values,
            y=labels,
            orientation="h",
            marker=dict(color=colors, line=dict(width=0)),
            text=[f"{v:.0f}%" for v in values],
            textposition="outside",
            textfont=dict(color="#e2e8f0", size=12, family="JetBrains Mono"),
        )
    )
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        height=220,
        margin=dict(l=10, r=50, t=10, b=10),
        xaxis=dict(
            range=[0, 105],
            gridcolor="rgba(56, 189, 248, 0.08)",
            tickfont=dict(color="#64748b"),
            title="",
        ),
        yaxis=dict(tickfont=dict(color="#cbd5e1", size=12)),
        showlegend=False,
    )
    return fig


def get_recommendations(
    score: float,
    weather: float,
    crew: float,
    equipment: float,
    cargo: float,
) -> list[tuple[str, str]]:
    recs: list[tuple[str, str]] = []
    level, _, _ = risk_level(score)

    if level == "LOW":
        recs.append(
            (
                "medium",
                "Maintain standard watchkeeping procedures and continue routine safety drills.",
            )
        )
    elif level == "MODERATE":
        recs.append(
            (
                "medium",
                "Increase bridge team awareness and verify passage plan against current conditions.",
            )
        )
    elif level == "HIGH":
        recs.append(
            (
                "high",
                "Consider delaying non-essential operations and brief all departments on heightened risk posture.",
            )
        )
    else:
        recs.append(
            (
                "high",
                "Activate contingency plans — evaluate diversion, sheltered anchorage, or operational pause.",
            )
        )

    if weather >= 60:
        recs.append(
            (
                "high" if weather >= 75 else "medium",
                "Reduce speed and increase CPA margins; monitor weather routing updates every watch.",
            )
        )
    if crew >= 60:
        recs.append(
            (
                "high" if crew >= 75 else "medium",
                "Implement fatigue risk management: rotate watches, enforce rest periods, limit overtime.",
            )
        )
    if equipment >= 60:
        recs.append(
            (
                "high" if equipment >= 75 else "medium",
                "Schedule immediate maintenance checks on critical machinery and navigation systems.",
            )
        )
    if cargo >= 60:
        recs.append(
            (
                "high" if cargo >= 75 else "medium",
                "Review lashing plans, stability calculations, and hazardous cargo segregation protocols.",
            )
        )

    if score < 40 and not any(v >= 60 for v in (weather, crew, equipment, cargo)):
        recs.append(
            (
                "medium",
                "Document current risk assessment in the ship's log for audit trail compliance.",
            )
        )

    return recs


# ---------------------------------------------------------------------------
# Sidebar inputs
# ---------------------------------------------------------------------------
with st.sidebar:
    st.markdown("### ⚓ Risk Parameters")
    st.markdown(
        '<p style="color:#64748b;font-size:0.85rem;margin-top:-0.5rem;">'
        "Adjust operational factors to compute real-time risk."
        "</p>",
        unsafe_allow_html=True,
    )
    st.divider()

    st.markdown('<p class="sidebar-section">Environmental</p>', unsafe_allow_html=True)
    weather = st.slider(
        "Weather condition",
        min_value=0,
        max_value=100,
        value=35,
        help="Sea state, visibility, wind, and precipitation impact.",
    )
    st.caption(f"Status: **{slider_hint(weather)}**")

    st.markdown('<p class="sidebar-section">Human factors</p>', unsafe_allow_html=True)
    crew = st.slider(
        "Crew fatigue",
        min_value=0,
        max_value=100,
        value=30,
        help="Rest hours, watch patterns, and crew workload.",
    )
    st.caption(f"Status: **{slider_hint(crew)}**")

    st.markdown('<p class="sidebar-section">Technical</p>', unsafe_allow_html=True)
    equipment = st.slider(
        "Equipment condition",
        min_value=0,
        max_value=100,
        value=25,
        help="Machinery reliability, nav systems, and maintenance backlog.",
    )
    st.caption(f"Status: **{slider_hint(equipment)}**")

    st.markdown('<p class="sidebar-section">Operations</p>', unsafe_allow_html=True)
    cargo = st.slider(
        "Cargo complexity",
        min_value=0,
        max_value=100,
        value=20,
        help="Cargo type, stowage, DG classes, and handling difficulty.",
    )
    st.caption(f"Status: **{slider_hint(cargo)}**")

    st.divider()
    st.markdown(
        '<p style="color:#475569;font-size:0.75rem;">Weights: Weather 30% · Crew 25% · '
        "Equipment 25% · Cargo 20%</p>",
        unsafe_allow_html=True,
    )

# ---------------------------------------------------------------------------
# Main content
# ---------------------------------------------------------------------------
st.markdown('<p class="main-header">Maritime Operational Risk Assessment</p>', unsafe_allow_html=True)
st.markdown(
    '<p class="sub-header">Real-time composite risk scoring for vessel operations</p>',
    unsafe_allow_html=True,
)

risk_score = compute_risk(weather, crew, equipment, cargo)
level_name, level_class, level_color = risk_level(risk_score)

factors = {
    "Weather": weather,
    "Crew fatigue": crew,
    "Equipment": equipment,
    "Cargo": cargo,
}

col_gauge, col_metrics = st.columns([1.35, 1], gap="large")

with col_gauge:
    st.plotly_chart(
        build_gauge(risk_score, level_color),
        width="stretch",
        config={"displayModeBar": False},
    )

with col_metrics:
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-label">Overall risk</div>
            <div class="metric-value {level_class}">{risk_score:.1f}%</div>
            <div style="margin-top:0.5rem;">
                <span class="factor-pill" style="background:rgba(56,189,248,0.15);color:#38bdf8;">
                    {level_name}
                </span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.markdown("<br>", unsafe_allow_html=True)

    m1, m2 = st.columns(2)
    with m1:
        st.metric("Highest factor", max(factors, key=factors.get), f"{max(factors.values()):.0f}%")
    with m2:
        st.metric("Lowest factor", min(factors, key=factors.get), f"{min(factors.values()):.0f}%")

    st.plotly_chart(
        build_factor_bar(factors),
        width="stretch",
        config={"displayModeBar": False},
    )

st.divider()

rec_col, detail_col = st.columns([1.2, 1], gap="large")

with rec_col:
    st.markdown("#### 📋 Operational recommendations")
    recommendations = get_recommendations(risk_score, weather, crew, equipment, cargo)
    for priority, text in recommendations:
        css_class = f"rec-card priority-{priority}"
        st.markdown(f'<div class="{css_class}">{text}</div>', unsafe_allow_html=True)

with detail_col:
    st.markdown("#### 🔍 Factor breakdown")
    for name, value in factors.items():
        weight_key = {
            "Weather": "weather",
            "Crew fatigue": "crew_fatigue",
            "Equipment": "equipment",
            "Cargo": "cargo",
        }[name]
        contribution = value * WEIGHTS[weight_key]
        st.progress(
            value / 100,
            text=f"{name}: {value}% (contributes {contribution:.1f} pts)",
        )

st.markdown(
    """
    <p style="text-align:center;color:#475569;font-size:0.75rem;margin-top:2rem;">
        Maritime Risk Dashboard · For operational planning support only · Not a substitute for formal SMS review
    </p>
    """,
    unsafe_allow_html=True,
)
