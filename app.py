"""EduWork Balance • Streamlit dashboard for student freelancers."""

from pathlib import Path
from planner import solve, earnings
import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go

ROOT = Path(__file__).parent
st.set_page_config(
    page_title="EduWork Balance",
    page_icon="◈",
    layout="wide",
    initial_sidebar_state="expanded",
)
st.markdown(
    "<style>" + (ROOT / "style.css").read_text(encoding="utf-8") + "</style>",
    unsafe_allow_html=True,
)
BG = "#fffaf4"
SURF = "#fffaf4"
GOLD = "#b1614e"
GOLD2 = "#c0894f"
TEAL = "#48816d"
CORAL = "#ac5066"
SLATE = "#826c9d"
CREAM = "#392b2a"
TEXT = "#392b2a"
TEXT2 = "#594644"
TEXT3 = "#705955"
MUTED = "#2e3148"

PALETTE = [
    GOLD,
    TEAL,
    CORAL,
    SLATE,
    GOLD2,
    "#a78bfa",
    "#34d399",
    "#fb923c",
    "#f472b6",
    "#60a5fa",
    "#4ade80",
    "#f87171",
]


def chart(fig, **kwargs):
    fig.update_layout(
        font_family="Segoe UI, Arial, sans-serif",
        font_size=13,
        legend_font_size=12,
        font_color=TEXT2,
        hoverlabel=dict(bgcolor=BG, font_color=TEXT),
        paper_bgcolor=BG,
        plot_bgcolor=BG,
    )
    if fig.data and fig.data[0].type in {"scatter", "bar", "heatmap"}:
        fig.update_xaxes(automargin=True, tickfont_size=12, title_font_size=13)
        fig.update_yaxes(automargin=True, tickfont_size=12, title_font_size=13)
    st.plotly_chart(fig, theme=None, **kwargs)


def style_fig(fig, title="", height=380):
    fig.update_layout(
        title=dict(text=title, font=dict(size=15, color=TEXT), x=0.035),
        paper_bgcolor=BG,
        plot_bgcolor=SURF,
        font=dict(family="Arial", color=TEXT2, size=11),
        height=height,
        margin=dict(l=20, r=20, t=48 if title else 20, b=20),
        legend=dict(
            bgcolor="rgba(255,250,244,.92)",
            bordercolor="#e8dbd1",
            borderwidth=1,
            font=dict(size=11, color=TEXT2),
        ),
        xaxis=dict(gridcolor="#e8dbd1", zerolinecolor="#e8dbd1", showline=False),
        yaxis=dict(gridcolor="#e8dbd1", zerolinecolor="#e8dbd1", showline=False),
    )
    return fig


# ─────────────────────────────────────────────────────────────────
# DATA
# ─────────────────────────────────────────────────────────────────
GIG_DATA = {
    "AI/ML Engineering": {
        "rate": 650,
        "demand": 95,
        "comp": 78,
        "icon": "🤖",
        "growth": 0.030,
        "color": GOLD,
    },
    "Python Development": {
        "rate": 450,
        "demand": 92,
        "comp": 65,
        "icon": "🐍",
        "growth": 0.024,
        "color": TEAL,
    },
    "Web Development": {
        "rate": 500,
        "demand": 90,
        "comp": 72,
        "icon": "🌐",
        "growth": 0.025,
        "color": SLATE,
    },
    "Data Analysis": {
        "rate": 380,
        "demand": 88,
        "comp": 58,
        "icon": "📊",
        "growth": 0.020,
        "color": GOLD2,
    },
    "UI/UX Design": {
        "rate": 400,
        "demand": 85,
        "comp": 60,
        "icon": "🎨",
        "growth": 0.022,
        "color": CORAL,
    },
    "Video Editing": {
        "rate": 280,
        "demand": 82,
        "comp": 45,
        "icon": "🎬",
        "growth": 0.015,
        "color": "#a78bfa",
    },
    "Social Media Mgmt": {
        "rate": 250,
        "demand": 80,
        "comp": 70,
        "icon": "📱",
        "growth": 0.016,
        "color": "#34d399",
    },
    "Content Creation": {
        "rate": 320,
        "demand": 78,
        "comp": 52,
        "icon": "✍️",
        "growth": 0.018,
        "color": "#fb923c",
    },
    "Graphic Design": {
        "rate": 350,
        "demand": 84,
        "comp": 62,
        "icon": "✏️",
        "growth": 0.019,
        "color": "#f472b6",
    },
    "Tutoring / Teaching": {
        "rate": 300,
        "demand": 86,
        "comp": 40,
        "icon": "📚",
        "growth": 0.017,
        "color": "#60a5fa",
    },
    "Mobile App Dev": {
        "rate": 550,
        "demand": 89,
        "comp": 68,
        "icon": "📲",
        "growth": 0.027,
        "color": "#4ade80",
    },
    "Cybersecurity": {
        "rate": 600,
        "demand": 87,
        "comp": 55,
        "icon": "🔐",
        "growth": 0.028,
        "color": "#f87171",
    },
}

SAMPLE = {
    "AI/ML Engineering": "ai_model_building",
    "Web Development": "web_dev",
    "UI/UX Design": "ui_design",
    "Video Editing": "video_editing",
    "Social Media Mgmt": "instagram_mgmt",
    "Content Creation": "content_creation",
    "Graphic Design": "graphics_design",
    "Data cleaning": "data_cleaning",
    "Reels editing": "reels_editing",
    "SEO projects": "seo_projects",
}
for work, icon, color in zip(
    list(SAMPLE)[-3:], ["◇", "▶", "◎"], ["#7ed9ff", "#ffafd2", "#c9b9fd"]
):
    GIG_DATA[work] = dict(
        icon=icon, color=color, rate=300, demand=60, comp=70, growth=0.015
    )
LEVELS = ["Beginner", "Intermediate", "Advanced", "Expert"]
LVL_MULT = {"Beginner": 0.65, "Intermediate": 0.85, "Advanced": 1.10, "Expert": 1.35}
LVL_BADGE = {
    "Beginner": "b-slate",
    "Intermediate": "b-teal",
    "Advanced": "b-gold",
    "Expert": "b-coral",
}

PLATFORMS = [
    "Internshala",
    "Upwork",
    "Fiverr",
    "LinkedIn",
    "Toptal",
    "Freelancer",
    "Instagram/WhatsApp",
    "PeoplePerHour",
]
SCHEDULES = [
    "Morning (6–10 AM)",
    "Afternoon (2–6 PM)",
    "Evening (6–10 PM)",
    "Late Night (10 PM–2 AM)",
    "Flexible",
]
PLAT_SCORE = {
    "Internshala": 72,
    "Upwork": 90,
    "Fiverr": 82,
    "LinkedIn": 87,
    "Toptal": 95,
    "Freelancer": 75,
    "Instagram/WhatsApp": 62,
    "PeoplePerHour": 78,
}


# ─────────────────────────────────────────────────────────────────
# HELPERS
# ─────────────────────────────────────────────────────────────────
def monthly_income(rate, hours, level):
    return round(rate * hours * 4)


def workload_index(hours, stress, sleep, gpa):
    raw = (
        (hours / 25) * 35
        + (stress / 10) * 30
        + max(0, (8 - sleep) / 8) * 20
        + max(0, (8 - gpa) / 8) * 15
    )
    return min(100, round(raw))


def gpa_impact(hours, stress, sleep):
    return round(max(0, (hours - 12) * 0.06 + stress * 0.10 - (sleep - 6) * 0.08), 2)


def ai_score(rate, demand, comp, level, hours, gpa, stress):
    return round(
        0.5 * 100 * rate / max(g["rate"] for g in GIG_DATA.values())
        + 0.3 * demand
        + 0.2 * (100 - comp),
        1,
    )


def col_risk(s):
    return CORAL if s >= 70 else GOLD if s >= 40 else TEAL


def col_score(s):
    return GOLD if s >= 70 else TEAL if s >= 45 else CORAL


# ─────────────────────────────────────────────────────────────────
# SIDEBAR
# ─────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown(
        """
    <div class='sb-brand'>
      <div class='sb-logo'>EduWork</div>
      <div class='sb-tag'>Student workspace</div>
    </div>
    """,
        unsafe_allow_html=True,
    )

    st.markdown("<div class='sb-section'>Academics</div>", unsafe_allow_html=True)
    gpa_current = st.slider("Current CGPA", 5.0, 10.0, 8.2, 0.1)
    semester = st.selectbox(
        "Semester", ["I", "II", "III", "IV", "V", "VI", "VII", "VIII"], index=3
    )
    branch = st.selectbox(
        "Branch",
        ["B.Tech AI & DS", "B.Tech CS", "B.Tech IT", "B.Tech ECE", "MCA", "MBA-Tech"],
    )

    st.markdown(
        "<div class='sb-section'>Skills</div>", unsafe_allow_html=True
    )

    selected_skills = st.multiselect(
        "Your Skills",
        list(GIG_DATA.keys()),
        default=["Web Development", "Data cleaning", "UI/UX Design"],
        label_visibility="collapsed",
    )
    if not selected_skills:
        st.info("Choose a skill to see your dashboard.")
        st.stop()
    skill_level = st.selectbox("Proficiency level", LEVELS, index=1)

    st.markdown(
        "<div class='sb-section'>Time & lifestyle</div>", unsafe_allow_html=True
    )

    free = st.slider("Hours free after classes", 0, 60, 28)
    study = (
        st.slider("Hours reserved for studying", 0, free or 1, min(free, 10))
        if free
        else 0
    )
    budget = min(25, free - study)
    requested = st.slider("Gig hours per week", 0, 40, 18)
    mode = st.radio(
        "Time allocation",
        ["Spread across skills", "Reach goal sooner"],
        horizontal=False,
    )
    caps = []
    with st.expander("Available paid hours by skill"):
        for sk in selected_skills:
            caps.append(st.slider(sk, 0, 25, 10, key="cap" + sk))
    sleep_hrs = st.slider("Sleep hours per night", 4, 10, 7)
    stress_lvl = st.slider("Stress level (1–10)", 1, 10, 4)
    schedule = st.selectbox("Preferred schedule", SCHEDULES)
    platform = st.multiselect(
        "Target platforms",
        PLATFORMS,
        default=["Internshala", "LinkedIn", "Upwork", "Fiverr"],
    )

    st.markdown("<div class='sb-section'>Financial goals</div>", unsafe_allow_html=True)
    target_income = st.number_input("Monthly Target (₹)", 5000, 150000, 25000, 1000)
    savings_pct = st.slider("Savings % of Income", 0, 60, 30)

    st.caption("Updates automatically · 25 paid hours/week maximum")


for i, gig in enumerate(GIG_DATA.values()):
    gig["color"] = [
        GOLD,
        "#7b739c",
        TEAL,
        "#93694c",
        "#8871ac",
        "#a97753",
        "#697b88",
        "#7e874a",
        CORAL,
        "#b0727a",
        "#537e89",
        "#a98b55",
        "#cf805e",
        "#749a8b",
        "#7f6188",
    ][i]
    gig["icon"] = "●"
rates_table = pd.read_csv(ROOT / "rates.csv")
level_key = "advanced" if skill_level == "Expert" else skill_level.lower()
group = rates_table[rates_table.experience_level == level_key].set_index("gig_type")
for name, gig in GIG_DATA.items():
    if name in SAMPLE:
        row = group.loc[SAMPLE[name]]
        gig.update(
            rate=round(row["median"] * 1.2)
            if skill_level == "Expert"
            else row["median"],
            demand=round(row["demand"] * 10, 1),
            comp=round(row["competition"] * 100, 1),
        )
    else:
        gig["rate"] = round(gig["rate"] * LVL_MULT[skill_level], 1)
rates = [GIG_DATA[sk]["rate"] for sk in selected_skills]
limit = min(budget, requested)
plans = solve(rates, caps, limit, target_income)
allocation = [0] * len(rates)
for _ in range(min(sum(caps), limit)):
    i = max(
        (i for i in range(len(rates)) if allocation[i] < caps[i]),
        key=lambda i: rates[i] / (1 + allocation[i]),
    )
    allocation[i] += 1
spread = tuple(allocation)
chosen = spread if mode.startswith("Spread") else plans["Exact check"]
hours_week = sum(chosen)
skill_breakdown = {
    s: dict(hours=h, income=round(h * r * 4))
    for s, h, r in zip(selected_skills, chosen, rates)
}
total_proj = sum(v["income"] for v in skill_breakdown.values())
burn = workload_index(hours_week, stress_lvl, sleep_hrs, gpa_current)
gpa_drop = (
    min(round(gpa_current - 5, 2), gpa_impact(hours_week, stress_lvl, sleep_hrs))
    if hours_week
    else 0
)
pred_gpa = round(max(5.0, gpa_current - gpa_drop), 2)
gap = target_income - total_proj
savings = round(total_proj * savings_pct / 100)
prim_g = GIG_DATA[selected_skills[0]]

status_col = TEAL if burn < 40 else GOLD if burn < 70 else CORAL
status_txt = (
    "Light load" if burn < 40 else "Moderate load" if burn < 70 else "Heavy load"
)
left, right = st.columns([1.75, 1], vertical_alignment="center")
with left:
    st.markdown(
        f"""<div class="hero"><div class="hero-eyebrow">Indore · Student gig planner</div>
<div class="hero-title">Edu<em>Work</em> Balance</div><div class="hero-desc">{branch} &nbsp; / &nbsp; Semester {semester} &nbsp; / &nbsp; {skill_level}<br>
{study}h study &nbsp; · &nbsp; {hours_week}h freelance &nbsp; · &nbsp; {free - study - hours_week}h unallocated</div></div>""",
        unsafe_allow_html=True,
    )
with right:
    st.markdown(
        f"""<div class="income-box"><div class="income-label">Four-week income estimate</div>
<div class="income-value">₹{total_proj:,}</div>
<div style="height:5px;border-radius:5px;background:#f9eae1;margin:.6rem 0"><div style="border-radius:5px;height:5px;background:var(--gold);width:{min(100, total_proj / target_income * 100)}%"></div></div>
<div class="income-sub">{total_proj / target_income:.0%} of your ₹{target_income:,} goal</div></div>""",
        unsafe_allow_html=True,
    )
if requested > hours_week:
    st.caption(
        f"Planned {hours_week} of {requested} requested hours. Study time, available work and the 25-hour cap take priority. Goal mode stops when your target is met."
    )
tab1, tab2, tab3, tab4, tab5, tab6, tab7 = st.tabs(
    [
        "Dashboard",
        "Forecast",
        "Gig ranker",
        "Burnout & GPA",
        "Savings",
        "Roadmap",
        "Planner lab",
    ]
)
with tab1:
    burn_c = col_risk(burn)
    hourly_eff = round(total_proj / (hours_week * 4)) if hours_week > 0 else 0

    st.markdown(
        f"""
    <div class='kpi-grid'>
      <div class='kpi-card gold'>
        <span class='kpi-icon'>◈</span>
        <div class='kpi-label'>Weekly earnings</div>
        <div class='kpi-value' style='color:var(--gold);'>₹{format(total_proj / 4, ',.2f').removesuffix('.00')}</div>
        <div class='kpi-delta pos'>{len(selected_skills)} {"skill" if len(selected_skills)==1 else "skills"} selected</div>
      </div>
      <div class='kpi-card teal'>
        <span class='kpi-icon'>⊞</span>
        <div class='kpi-label'>Hourly rate</div>
        <div class='kpi-value' style='color:var(--teal);'>₹{hourly_eff}</div>
        <div class='kpi-delta'>{skill_level} · blended</div>
      </div>
      <div class='kpi-card coral'>
        <span class='kpi-icon'>◎</span>
        <div class='kpi-label'>Workload index</div>
        <div class='kpi-value' style='color:{burn_c};'>{burn}<small> / 100</small></div>
        <div class='kpi-delta {"neg" if burn > 65 else "pos"}'>{status_txt}</div>
      </div>
      <div class='kpi-card slate'>
        <span class='kpi-icon'>◻</span>
        <div class='kpi-label'>Four-week savings</div>
        <div class='kpi-value' style='color:var(--slate);'>₹{savings:,}</div>
        <div class='kpi-delta pos'>{savings_pct}% set aside</div>
      </div>
    </div>
    """,
        unsafe_allow_html=True,
    )

    c1, c2 = st.columns(2)
    with c1:
        st.markdown("<div class='sh'>Income by skill</div>", unsafe_allow_html=True)
        fig = go.Figure(
            go.Pie(
                labels=selected_skills,
                values=[v["income"] for v in skill_breakdown.values()],
                hole=0.70,
                marker=dict(
                    colors=[GIG_DATA[sk]["color"] for sk in selected_skills],
                    line=dict(width=3, color=SURF),
                ),
                textinfo="percent",
                insidetextfont=dict(color="white", size=14),
                textposition="inside",
                sort=False,
                hovertemplate="%{label} · ₹%{value:,}<extra></extra>",
            )
        )
        fig.update_layout(
            height=320,
            paper_bgcolor=SURF,
            margin=dict(t=18, b=18, l=12, r=12),
            legend=dict(
                font_color=TEXT, orientation="h", y=-0.04, x=0.5, xanchor="center"
            ),
            annotations=[
                dict(
                    text=f"<b>{hours_week} h</b><br>per week",
                    x=0.5,
                    y=0.5,
                    font=dict(size=17, color=CREAM),
                    showarrow=False,
                )
            ],
        )
        if total_proj:
            chart(fig, width="stretch")
        else:
            st.info(
                "No paid hours available this week. Adjust the sidebar to explore a different plan."
            )
    avg_demand = round(np.mean([GIG_DATA[s]["demand"] for s in selected_skills]))
    avg_comp = round(np.mean([GIG_DATA[s]["comp"] for s in selected_skills]))
    with c2:
        st.markdown("<div class='sh'>Performance radar</div>", unsafe_allow_html=True)
        cats = ["Income", "Demand", "Low competition", "CGPA", "Balance", "Sleep"]
        vals = [
            min(100, round(total_proj / target_income * 100)),
            avg_demand,
            100 - avg_comp,
            min(100, int((1 - gpa_drop / gpa_current) * 100)),
            max(0, 100 - burn),
            min(100, int(sleep_hrs / 10 * 100)),
        ]
        v_c = vals + [vals[0]]
        c_c = cats + [cats[0]]

        fig_r = go.Figure()
        fig_r.add_trace(
            go.Scatterpolar(
                r=v_c,
                theta=c_c,
                fill="toself",
                fillcolor="rgba(185,102,80,.24)",
                line=dict(color=GOLD, width=2),
                name="Your plan",
            )
        )
        fig_r.add_trace(
            go.Scatterpolar(
                r=[80] * len(c_c),
                theta=c_c,
                fill="toself",
                fillcolor="rgba(95,207,176,0.03)",
                line=dict(color=TEAL, width=1, dash="dot"),
                name="Reference (80)",
            )
        )
        fig_r.update_layout(
            polar=dict(
                radialaxis=dict(
                    visible=True,
                    angle=30,range=[0, 100],
                    gridcolor="#e8dbd1",
                    tickfont=dict(size=10, color=TEXT3),
                    tickvals=[25, 50, 75, 100],
                ),
                angularaxis=dict(
                    gridcolor="#e8dbd1", tickfont=dict(size=12, color=TEXT2)
                ),
                bgcolor=SURF,
            ),
            paper_bgcolor=BG,
            height=320,
            margin=dict(l=56, r=56, t=32, b=36),
            legend=dict(
                bgcolor="rgba(0,0,0,0)",
                bordercolor="#e8dbd1",
                orientation="h",
                x=0.5,
                xanchor="center",
                y=-0.1,
                font=dict(size=12, color=TEXT2),
            ),
        )
        chart(fig_r, width="stretch", config={"displayModeBar": False})

    st.markdown(
        f"""
    <div class='stat-row'>
      <div class='stat-item'>
        <div class='stat-val' style='color:var(--gold);'>₹{total_proj * 12:,}</div>
        <div class='stat-lbl'>Annual estimate</div>
      </div>
      <div class='stat-item'>
        <div class='stat-val' style='color:var(--teal);'>{hours_week}h</div>
        <div class='stat-lbl'>Weekly work</div>
      </div>
      <div class='stat-item'>
        <div class='stat-val' style='color:{"var(--teal)" if pred_gpa >= 8 else "var(--gold)" if pred_gpa >= 7 else "var(--coral)"};'>{pred_gpa}</div>
        <div class='stat-lbl'>CGPA scenario</div>
      </div>
    </div>
    """,
        unsafe_allow_html=True,
    )

    # ── Multi-skill income breakdown table ──
    if selected_skills:
        st.markdown(
            "<div class='sh'>Earnings breakdown</div>", unsafe_allow_html=True
        )
        rows_html = ""
        for sk in selected_skills:
            info = skill_breakdown[sk]
            g = GIG_DATA[sk]
            pct = round(info["income"] / total_proj * 100) if total_proj > 0 else 0
            rows_html += f"""
            <tr class='primary'>
              <td><span style='font-size:1.1rem;margin-right:.5rem;'>{g["icon"]}</span>{sk}</td>
              <td><span style='font-size:.83rem;color:var(--text3);'>{info["hours"]}h/wk</span></td>
              <td>
                <div style='display:flex;align-items:center;gap:.75rem;'>
                  <div style='flex:1;background:var(--surface3);border-radius:999px;height:3px;min-width:80px;'>
                    <div style='width:{pct}%;height:100%;background:{g["color"]};border-radius:999px;'></div>
                  </div>
                  <span style='font-size:.83rem;color:{g["color"]};'>{pct}%</span>
                </div>
              </td>
              <td style='text-align:right;font-size:1.1rem;font-weight:600;color:var(--gold);'>₹{info["income"]:,}</td>
            </tr>"""

        st.html(f"""
        <table class='gig-table'>
          <thead><tr>
            <th>Skill</th><th>Hours per week</th><th>Income share</th>
            <th style='text-align:right;'>Four-week income</th>
          </tr></thead>
          <tbody>
            {rows_html}
            <tr style='border-top:1px solid rgba(201,169,110,.2);'>
              <td colspan='3' style='color:var(--text3);font-size:.83rem;letter-spacing:.1em;'>Total</td>
              <td style='text-align:right;font-size:1.3rem;font-weight:600;color:var(--gold);'>₹{total_proj:,}</td>
            </tr>
          </tbody>
        </table>
        """)

    # ── Two-column section ──

    c1, c2 = st.columns([1, 1])
    with c1:
        st.markdown("<div class='sh'>Portfolio metrics</div>", unsafe_allow_html=True)
        avg_demand = round(
            sum(GIG_DATA[s]["demand"] for s in selected_skills) / len(selected_skills)
        )
        avg_comp = round(
            sum(GIG_DATA[s]["comp"] for s in selected_skills) / len(selected_skills)
        )
        avg_growth = sum(GIG_DATA[s]["growth"] for s in selected_skills) / len(
            selected_skills
        )

        metrics = [
            ("Market Demand", avg_demand, GOLD, "Avg across your skills"),
            ("Competition Index", avg_comp, CORAL, "Lower is better"),
            (
                "Goal Achievement",
                min(100, round(total_proj / target_income * 100)),
                TEAL,
                f"₹{target_income:,} target",
            ),
            (
                "Study share",
                round(study / max(1, free) * 100),
                SLATE,
                f"{study}h of {free}h",
            ),
            (
                "Sleep hours",
                min(100, int(sleep_hrs / 10 * 100)),
                TEAL,
                f"{sleep_hrs}h / night",
            ),
            ("Balance Score", max(0, 100 - burn), GOLD, f"{burn}/100 load"),
        ]
        for label, val, color, hint in metrics:
            st.markdown(
                f"""
            <div class='bar-wrap'>
              <div class='bar-row'>
                <span class='bar-label'>{label}</span>
                <div style='display:flex;align-items:center;gap:.75rem;'>
                  <span style='font-size:.83rem;color:var(--text3);'>{hint}</span>
                  <span class='bar-pct' style='color:{color};'>{val}%</span>
                </div>
              </div>
              <div class='bar-bg'>
                <div class='bar-fill' style='width:{val}%;background:{color};'></div>
              </div>
            </div>
            """,
                unsafe_allow_html=True,
            )

    with c2:
        if platform:
            st.markdown(
                "<div class='sh'>Platform opportunity</div>", unsafe_allow_html=True
            )
            p_vals = [PLAT_SCORE.get(p, 70) for p in platform]
            fig_p = go.Figure(
                go.Bar(
                    x=platform,
                    y=p_vals,
                    marker=dict(
                        color=p_vals,
                        colorscale=[[0, CORAL], [0.5, SLATE], [1, GOLD]],
                        showscale=False,
                        line=dict(width=0),
                    ),
                    text=[f"{v}" for v in p_vals],
                    textposition="outside",
                    textfont=dict(color=TEXT2, size=12, family="Arial"),
                )
            )
            style_fig(fig_p, "", 210)
            fig_p.update_layout(yaxis=dict(range=[0, 112]), showlegend=False)
            chart(fig_p, width="stretch", config={"displayModeBar": False})

            st.caption(
                "Illustrative platform scores from the original project, not live demand."
            )
    if gap > 0:
        st.warning(
            f"₹{gap:,} short of your four-week goal. Compare allocations in Planner lab."
        )
    else:
        st.success(f"Goal met with ₹{abs(gap):,} to spare over four weeks.")
    st.caption(
        "Income uses sample or illustrative rates. Workload and CGPA are what-if indicators only. See Planner lab for assumptions."
    )
with tab2:
    st.caption(
        "Four-week periods at constant hours. The band shows −25% to +30% scenarios, not statistical uncertainty."
    )
    growth = st.slider("Monthly rate growth assumption (%)", 0.0, 5.0, 1.0, 0.25)
    reserve = st.slider("Extra expense buffer (%)", 0, 30, 5)
    months = 24
    mlab = [f"M{i + 1}" for i in range(months)]
    total_r = sum(GIG_DATA[s]["rate"] for s in selected_skills)

    fig_fc = go.Figure()
    cumulative = [0] * months

    for idx, sk in enumerate(selected_skills):
        g2 = GIG_DATA[sk]

        line = [
            round(skill_breakdown[sk]["income"] * (1 + growth / 100) ** i)
            for i in range(months)
        ]
        for i in range(months):
            cumulative[i] += line[i]
        fig_fc.add_trace(
            go.Scatter(
                x=mlab,
                y=line,
                mode="lines",
                line=dict(color=g2["color"], width=1.5, shape="spline", dash="dot"),
                name=sk,
                opacity=0.9,
            )
        )

    low = [round(v * 0.75) for v in cumulative]
    high = [round(v * 1.30) for v in cumulative]
    fig_fc.add_trace(
        go.Scatter(
            x=mlab + mlab[::-1],
            y=high + low[::-1],
            fill="toself",
            fillcolor="rgba(190,128,90,.17)",
            line=dict(width=0),
            name="Scenario range",
            hoverinfo="skip",
        )
    )
    fig_fc.add_trace(
        go.Scatter(
            x=mlab,
            y=cumulative,
            mode="lines",
            line=dict(color=GOLD, width=3, shape="spline"),
            fill="tozeroy",
            fillcolor="rgba(190,128,90,.10)",
            name="Total",
        )
    )
    fig_fc.add_hline(
        y=target_income,
        line_dash="dash",
        line_color=CORAL,
        line_width=1.2,
        annotation_text=f"  Target ₹{target_income:,}",
        annotation_font_color=CORAL,
        annotation_font_size=12,
        annotation_font_family="Arial",
    )
    style_fig(fig_fc, "24-month income projection", 420)
    fig_fc.update_layout(hovermode="x unified")
    chart(fig_fc, width="stretch", config={"displayModeBar": False})

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.metric("Month 1", f"₹{cumulative[0]:,}")
    with c2:
        st.metric(
            "Month 6",
            f"₹{cumulative[5]:,}",
            delta=f"+₹{cumulative[5] - cumulative[0]:,}",
        )
    with c3:
        st.metric(
            "Month 12",
            f"₹{cumulative[11]:,}",
            delta=f"+₹{cumulative[11] - cumulative[0]:,}",
        )
    with c4:
        st.metric(
            "Month 24",
            f"₹{cumulative[23]:,}",
            delta=f"+₹{cumulative[23] - cumulative[0]:,}",
        )

    st.markdown(
        "<div class='sh'>Monthly breakdown</div>", unsafe_allow_html=True
    )
    sav_mo = [round(v * savings_pct / 100) for v in cumulative]
    expense_buffer = [round(v * reserve / 100) for v in cumulative]
    df_t = pd.DataFrame(
        {
            "Month": [f"Month {i + 1}" for i in range(24)],
            "Gross": [f"₹{cumulative[i]:,}" for i in range(24)],
            "Buffer": [f"₹{expense_buffer[i]:,}" for i in range(24)],
            "Savings": [f"₹{sav_mo[i]:,}" for i in range(24)],
            "Spendable": [
                f"₹{cumulative[i] - sav_mo[i] - expense_buffer[i]:,}" for i in range(24)
            ],
            "Growth": ["—"]
            + [
                f"+{round((cumulative[i] - cumulative[0]) / max(1, cumulative[0]) * 100)}%"
                for i in range(1, 24)
            ],
        }
    )
    st.download_button(
        "Export forecast",
        df_t.to_csv(index=False).encode("utf-8-sig"),
        "forecast.csv",
        "text/csv",
    )
    st.dataframe(df_t, width="stretch", hide_index=True)

# ══════════════════════════════════════════════════════════════════
# TAB 3 — GIG RANKER
# ══════════════════════════════════════════════════════════════════
with tab3:
    st.caption(
        "Ranking weights: 50% relative hourly rate, 30% demand and 20% lower competition. Sample data and illustrative skills are labelled in Planner lab."
    )
    rows = []
    for gig, gd in GIG_DATA.items():
        sc = ai_score(
            gd["rate"],
            gd["demand"],
            gd["comp"],
            skill_level,
            hours_week,
            gpa_current,
            stress_lvl,
        )
        rows.append(
            {
                "Icon": gd["icon"],
                "Gig": gig,
                "Rate/hr": gd["rate"],
                "Demand": gd["demand"],
                "Competition": gd["comp"],
                "Score": sc,
                "Monthly Est": monthly_income(gd["rate"], hours_week, skill_level),
                "Color": gd["color"],
            }
        )
    df_rank = (
        pd.DataFrame(rows).sort_values("Score", ascending=False).reset_index(drop=True)
    )

    c1, c2 = st.columns([1, 1.1])

    with c1:
        st.markdown("<div class='sh'>Opportunity ranking</div>", unsafe_allow_html=True)
        for i, row in df_rank.iterrows():
            color = col_score(row["Score"])
            is_sel = "selected" if row["Gig"] in selected_skills else ""
            rank_i = ["①", "②", "③"][i] if i < 3 else f"#{i + 1}"
            sel_badge = (
                "<span class='badge b-gold' style='margin-left:.5rem;font-size:.72rem;'>SELECTED</span>"
                if row["Gig"] in selected_skills
                else ""
            )
            st.markdown(
                f"""
            <div class='rank-card {is_sel}'>
              <div style='display:flex;align-items:center;gap:.85rem;'>
                <span style='font-size:.93rem;min-width:24px;color:var(--text3);'>{rank_i}</span>
                <span style='font-size:1.2rem;'>{row["Icon"]}</span>
                <div>
                  <div style='font-size:.93rem;font-weight:500;color:var(--text);'>{row["Gig"]}{sel_badge}</div>
                  <div style='font-size:.83rem;color:var(--text3);margin-top:.1rem;'>{"Sample" if row["Gig"] in SAMPLE and skill_level != "Expert" else "Illustrative"} · ₹{row["Rate/hr"]:g}/hr &nbsp;·&nbsp; ₹{row["Monthly Est"]:,}/mo</div>
                </div>
              </div>
              <div style='text-align:right;'>
                <div style='font-size:1.25rem;font-weight:600;color:{color};line-height:1;'>{row["Score"]:.0f}</div>
                <div style='font-size:.72rem;color:var(--text3);'>SCORE</div>
              </div>
            </div>""",
                unsafe_allow_html=True,
            )

    with c2:
        st.markdown(
            "<div class='sh'>Demand vs competition</div>", unsafe_allow_html=True
        )
        fig_sc = go.Figure()
        for _, row in df_rank.iterrows():
            is_sel = row["Gig"] in selected_skills
            fig_sc.add_trace(
                go.Scatter(
                    x=[row["Competition"]],
                    y=[row["Demand"]],
                    mode="markers+text",
                    marker=dict(
                        size=22 if is_sel else 13,
                        color=row["Color"],
                        opacity=1 if is_sel else 0.5,
                        line=dict(
                            width=2 if is_sel else 0, color="rgba(255,255,255,.3)"
                        ),
                    ),
                    text=[str(_ + 1)],
                    textposition="middle right",
                    textfont=dict(size=11),
                    name=row["Gig"],
                    hovertemplate=f"<b>{row['Gig']}</b><br>Demand: {row['Demand']}%<br>Competition: {row['Competition']}%<extra></extra>",
                )
            )
        style_fig(fig_sc, "", 390)
        fig_sc.update_layout(
            xaxis_title="Competition % →",
            yaxis_title="Market Demand % →",
            showlegend=False,
            xaxis=dict(range=[25, 100]),
            yaxis=dict(range=[40, 105]),
        )
        chart(fig_sc, width="stretch", config={"displayModeBar": False})

        st.markdown(
            "<div class='sh'>Hourly rates by skill</div>", unsafe_allow_html=True
        )
        fig_r2 = go.Figure(
            go.Bar(
                y=df_rank["Gig"], orientation="h",
                x=df_rank["Rate/hr"],
                marker=dict(
                    color=[row["Color"] for _, row in df_rank.iterrows()],
                    line=dict(width=0),
                    opacity=[
                        1 if row["Gig"] in selected_skills else 0.4
                        for _, row in df_rank.iterrows()
                    ],
                ),
                text=[f"₹{v:g}" for v in df_rank["Rate/hr"]],
                textposition="outside",
                textfont=dict(color=TEXT2, size=12, family="Arial"),
            )
        )
        style_fig(fig_r2, "", 545)
        fig_r2.update_layout(showlegend=False, yaxis=dict(autorange="reversed"), xaxis=dict(range=[0, df_rank["Rate/hr"].max()*1.45], visible=False), margin=dict(l=12,r=14,t=12,b=12))
        chart(fig_r2, width="stretch", config={"displayModeBar": False})

# ══════════════════════════════════════════════════════════════════
# TAB 4 — BURNOUT & GPA
# ══════════════════════════════════════════════════════════════════
with tab4:
    st.caption(
        "Workload index and GPA scenarios use illustrative assumptions. They cannot diagnose burnout or predict your grades."
    )
    c1, c2 = st.columns(2)

    with c1:
        st.markdown("<div class='sh'>Workload gauge</div>", unsafe_allow_html=True)
        burn_c2 = col_risk(burn)
        fig_g = go.Figure(
            go.Indicator(
                mode="gauge+number+delta",
                value=burn,
                delta={
                    "reference": 40,
                    "increasing": {"color": CORAL},
                    "decreasing": {"color": TEAL},
                },
                number={
                    "suffix": "/100",
                    "font": {"family": "Georgia", "size": 36, "color": burn_c2},
                },
                gauge={
                    "axis": {
                        "range": [0, 100],
                        "tickcolor": TEXT3,
                        "tickfont": {"color": TEXT3, "size": 11},
                    },
                    "bar": {"color": burn_c2, "thickness": 0.2},
                    "bgcolor": SURF,
                    "borderwidth": 0,
                    "steps": [
                        {"range": [0, 40], "color": "rgba(95,207,176,.06)"},
                        {"range": [40, 70], "color": "rgba(201,169,110,.06)"},
                        {"range": [70, 100], "color": "rgba(232,123,106,.06)"},
                    ],
                    "threshold": {
                        "line": {"color": CORAL, "width": 2},
                        "thickness": 0.7,
                        "value": 75,
                    },
                },
            )
        )
        fig_g.update_layout(
            paper_bgcolor=BG,
            height=280,
            margin=dict(l=30, r=30, t=15, b=10),
            font=dict(color=TEXT2),
        )
        chart(fig_g, width="stretch", config={"displayModeBar": False})

        cls = "a-ok" if burn < 40 else "a-warn" if burn < 70 else "a-bad"

        rec = "Compare another study and work split in the sidebar."
        lbl = status_txt
        st.markdown(
            f"<div class='alert {cls}'><strong>{lbl}</strong> — {rec}</div>",
            unsafe_allow_html=True,
        )

        st.markdown("<div class='sh'>Workload factors</div>", unsafe_allow_html=True)
        for fn, fv, fh in [
            ("Work Load", int(hours_week / 25 * 100), f"{hours_week}h vs 25h cap"),
            (
                "Stress Level",
                int(stress_lvl / 10 * 100),
                f"Self-reported {stress_lvl}/10",
            ),
            (
                "Sleep Deficit",
                max(0, int((8 - sleep_hrs) / 8 * 100)),
                f"{sleep_hrs}h vs 8h reference",
            ),
        ]:
            fc = CORAL if fv > 70 else GOLD if fv > 40 else TEAL
            st.markdown(
                f"""
            <div class='bar-wrap'>
              <div class='bar-row'>
                <span class='bar-label'>{fn}</span>
                <span class='bar-pct' style='color:{fc};'>{fv}%</span>
              </div>
              <div style='font-size:.83rem;color:var(--text3);margin-bottom:.3rem;'>{fh}</div>
              <div class='bar-bg'><div class='bar-fill' style='width:{fv}%;background:{fc};'></div></div>
            </div>""",
                unsafe_allow_html=True,
            )

    with c2:
        st.markdown(
            "<div class='sh'>CGPA · eight-term scenario</div>", unsafe_allow_html=True
        )
        sems = list(range(1, 9))

        base_gpas = [gpa_current for _ in sems]
        with_gig_gpa = [round(max(5, gpa_current - gpa_drop * i / 8), 2) for i in sems]

        fig_gpa = go.Figure()
        fig_gpa.add_hrect(
            y0=0,
            y1=7,
            fillcolor="rgba(232,123,106,.04)",
            line_width=0,
            annotation_text="Below 7.0 GPA Zone",
            annotation_font_color=CORAL,
            annotation_font_size=12,
            annotation_font_family="Arial",
            annotation_position="top left",
        )
        fig_gpa.add_trace(
            go.Scatter(
                x=sems,
                y=base_gpas,
                mode="lines+markers",
                line=dict(color=TEAL, width=2, shape="spline"),
                marker=dict(size=6, color=TEAL, line=dict(width=2, color=BG)),
                name="Current baseline",
            )
        )
        fig_gpa.add_trace(
            go.Scatter(
                x=sems,
                y=with_gig_gpa,
                mode="lines+markers",
                line=dict(color=CORAL, width=2, dash="dot", shape="spline"),
                marker=dict(size=6, color=CORAL, line=dict(width=2, color=BG)),
                name="Illustrative scenario",
            )
        )
        style_fig(fig_gpa, "", 295)
        fig_gpa.update_layout(
            xaxis=dict(
                title="Semester", tickvals=sems, ticktext=[f"S{s}" for s in sems]
            ),
            yaxis=dict(title="CGPA", range=[4.9, 10.5]),
            hovermode="x unified",
        )
        chart(fig_gpa, width="stretch", config={"displayModeBar": False})

        st.markdown(
            f"""
        <div style='display:grid;grid-template-columns:1fr 1fr 1fr;gap:.65rem;margin-top:.5rem;'>
          <div class='kpi-card teal' style='padding:1rem;'>
            <div class='kpi-label'>Current</div>
            <div class='kpi-value' style='font-size:1.6rem;color:var(--teal);'>{gpa_current}</div>
          </div>
          <div class='kpi-card gold' style='padding:1rem;'>
            <div class='kpi-label'>Scenario</div>
            <div class='kpi-value' style='font-size:1.6rem;color:{"var(--teal)" if pred_gpa >= 8 else "var(--gold)" if pred_gpa >= 7 else "var(--coral)"};'>{pred_gpa}</div>
          </div>
          <div class='kpi-card coral' style='padding:1rem;'>
            <div class='kpi-label'>Gap</div>
            <div class='kpi-value' style='font-size:1.6rem;color:var(--coral);'>-{gpa_drop}</div>
          </div>
        </div>""",
            unsafe_allow_html=True,
        )

    st.markdown(
        "<div class='sh'>Workload map — Hours × Stress Level</div>",
        unsafe_allow_html=True,
    )
    h_range = list(range(26))
    s_range = list(range(1, 11))
    z = [
        [workload_index(h, s, sleep_hrs, gpa_current) for h in h_range] for s in s_range
    ]

    fig_h = go.Figure(
        go.Heatmap(
            z=z,
            x=[f"{h}h" for h in h_range],
            y=[f"S{s}" for s in s_range],
            colorscale=[
                [0, SURF],
                [0.35, "rgba(95,207,176,.7)"],
                [0.55, "rgba(201,169,110,.8)"],
                [1, CORAL],
            ],
            showscale=False,
            hovertemplate="Hours: %{x}<br>Stress: %{y}<br>Load: %{z}/100<extra></extra>",
            zmin=0,
            zmax=100,
        )
    )
    fig_h.add_trace(
        go.Scatter(
            x=[f"{hours_week}h"],
            y=[f"S{stress_lvl}"],
            mode="markers+text",
            marker=dict(
                symbol="star", size=16, color=GOLD, line=dict(color=BG, width=2)
            ),
            text=["  YOU"],
            textfont=dict(color=GOLD, size=12, family="Arial"),
            textposition="middle right",
            name="Your Position",
        )
    )
    style_fig(fig_h, "", 340)
    fig_h.update_layout(xaxis_title="Hours / Week →", yaxis_title="Stress Level →")
    chart(fig_h, width="stretch", config={"displayModeBar": False})

# ══════════════════════════════════════════════════════════════════
# TAB 5 — SAVINGS
# ══════════════════════════════════════════════════════════════════
with tab5:
    st.caption(
        "Illustrative monthly deposits and annual return assumptions. Actual returns vary. The budget split is an example."
    )
    months_p = 36
    mlab_p = [f"M{i + 1}" for i in range(months_p)]
    monthly_sav = round(total_proj * savings_pct / 100)
    cum_simple = [monthly_sav * (i + 1) for i in range(months_p)]

    cum_invest = [0] * months_p
    run = 0
    for i in range(months_p):
        run = (run + monthly_sav) * (1 + 0.08 / 12)
        cum_invest[i] = round(run)

    cum_sip = [0] * months_p
    run2 = 0
    for i in range(months_p):
        run2 = (run2 + monthly_sav) * (1 + 0.12 / 12)
        cum_sip[i] = round(run2)

    fig_s = go.Figure()
    fig_s.add_trace(
        go.Bar(
            x=mlab_p,
            y=[monthly_sav] * months_p,
            marker_color="rgba(201,169,110,.1)",
            name="Monthly Saving",
            yaxis="y2",
        )
    )
    fig_s.add_trace(
        go.Scatter(
            x=mlab_p,
            y=cum_simple,
            mode="lines",
            line=dict(color=TEXT3, width=1.5, dash="dot", shape="spline"),
            name="Simple Cumulative",
        )
    )
    fig_s.add_trace(
        go.Scatter(
            x=mlab_p,
            y=cum_invest,
            mode="lines",
            line=dict(color=TEAL, width=2.5, shape="spline"),
            fill="tozeroy",
            fillcolor="rgba(95,207,176,.03)",
            name="Invested @ 8% p.a.",
        )
    )
    fig_s.add_trace(
        go.Scatter(
            x=mlab_p,
            y=cum_sip,
            mode="lines",
            line=dict(color=GOLD, width=3, shape="spline"),
            fill="tonexty",
            fillcolor="rgba(190,128,90,.10)",
            name="SIP @ 12% p.a.",
        )
    )
    style_fig(fig_s, "36-month savings scenarios", 420)
    fig_s.update_layout(
        yaxis2=dict(
            overlaying="y",
            side="right",
            showgrid=False,
            tickfont=dict(color=TEXT3, size=9),
        ),
        hovermode="x unified",
    )
    chart(fig_s, width="stretch", config={"displayModeBar": False})

    c1, c2 = st.columns([1, 1.5])

    with c1:
        st.markdown("<div class='sh'>Budget allocation</div>", unsafe_allow_html=True)
        s_pct = savings_pct
        rent = max(5, 38 - s_pct // 2)
        rest = 100 - s_pct - rent
        transp = max(5, rest // 3)
        entert = max(5, rest // 3)
        emerg = max(3, rest - transp - entert)
        fig_pie = go.Figure(
            go.Pie(
                labels=[
                    "Savings",
                    "Rent & Food",
                    "Transport",
                    "Entertainment",
                    "Emergency",
                ],
                values=[s_pct, rent, transp, entert, emerg],
                hole=0.64,
                marker=dict(
                    colors=[GOLD, TEAL, SLATE, CORAL, "#a78bfa"],
                    line=dict(width=2, color=BG),
                ),
                textfont=dict(family="Arial", size=11, color=TEXT),
                hovertemplate="%{label}: %{value}%<extra></extra>",
            )
        )
        fig_pie.add_annotation(
            text=f"<b>₹{total_proj:,}</b>",
            x=0.5,
            y=0.5,
            showarrow=False,
            font=dict(size=16, color=TEXT),
        )
        fig_pie.update_layout(
            paper_bgcolor=BG,
            height=365,
            margin=dict(l=12, r=12, t=20, b=8),
            legend=dict(orientation="h",x=.5,xanchor="center",y=-.04,font=dict(color=TEXT2,size=12),bgcolor="rgba(0,0,0,0)"),
            showlegend=True,
        )
        chart(fig_pie, width="stretch", config={"displayModeBar": False})

    with c2:
        st.markdown("<div class='sh'>Savings milestones</div>", unsafe_allow_html=True)
        for icon, month, amt, label in [
            ("◈", "Month 3", f"₹{monthly_sav * 3:,}", "Emergency fund starter"),
            ("◻", "Month 6", f"₹{monthly_sav * 6:,}", "Equipment & upskilling"),
            ("↗", "Month 12", f"₹{cum_invest[11]:,}", "First portfolio @ 8% p.a."),
            ("⊞", "Month 18", f"₹{cum_sip[17]:,}", "SIP corpus @ 12% p.a."),
            ("◎", "Month 24", f"₹{cum_invest[23]:,}", "Post-grad / cert fund"),
            ("★", "Month 36", f"₹{cum_sip[35]:,}", "3-year wealth corpus"),
        ]:
            st.markdown(
                f"""
            <div class='milestone'>
              <span style='font-size:1.2rem;color:var(--gold);'>{icon}</span>
              <div style='flex:1;'>
                <div style='display:flex;justify-content:space-between;align-items:center;'>
                  <span style='font-size:.72rem;color:var(--text3);text-transform:uppercase;letter-spacing:.14em;'>{month}</span>
                  <span style='font-size:1.1rem;font-weight:600;color:var(--gold);'>{amt}</span>
                </div>
                <div style='font-size:.93rem;color:var(--text2);margin-top:.15rem;'>{label}</div>
              </div>
            </div>""",
                unsafe_allow_html=True,
            )

# ══════════════════════════════════════════════════════════════════
# TAB 6 — ROADMAP
# ══════════════════════════════════════════════════════════════════
with tab6:
    st.markdown(
        "<div class='sh'>Your freelance roadmap</div>", unsafe_allow_html=True
    )

    next_lvl = LEVELS[min(3, LEVELS.index(skill_level) + 1)]
    plat_str = ", ".join(platform[:2]) if platform else "Internshala, LinkedIn"
    skills_disp = ", ".join([f"{GIG_DATA[s]['icon']} {s}" for s in selected_skills[:3]])
    m_sav_r = round(total_proj * savings_pct / 100)

    for phase, period, title, desc in [
        (
            "I",
            "Weeks 1–4",
            "Foundation",
            f"Set up profiles on <strong style='color:var(--gold);'>{plat_str}</strong>. "
            f"Build 2–3 portfolio pieces covering: <strong>{skills_disp}</strong>. "
            f"Join NMIMS freelance groups and relevant Discord communities.",
        ),
        (
            "II",
            "Weeks 5–8",
            "First Clients",
            f"Apply to 10–15 listings per week across your {len(selected_skills)} skill(s). "
            f"Offer a small paid trial and agree on a clear scope before you begin.",
        ),
        (
            "III",
            "Weeks 9–16",
            "Rate Scaling",
            f"Raise to full market rates. Cap at <strong>{hours_week}h/week</strong> to protect CGPA "
            f"(target ≥ {max(5.0, gpa_current - 0.3):.1f}). Diversify client base across platforms.",
        ),
        (
            "IV",
            "Month 4–6",
            "Stabilise & Automate",
            f"Target <strong style='color:var(--gold);'>₹{target_income:,}/month</strong> combined. "
            f"Automate invoicing and proposals. Pursue retainer clients. "
            f"Model savings of <strong>₹{m_sav_r:,}/month</strong>.",
        ),
        (
            "V",
            "Month 6–12",
            "Expert Tier",
            f"Level up to <strong style='color:var(--teal);'>{next_lvl}</strong> via certifications. "
            f"Review completed projects, gather client feedback and revisit your rates. "
            f"Explore international clients on Upwork / Toptal.",
        ),
    ]:
        st.markdown(
            f"""
        <div class='rm-item'>
          <div class='rm-node'>
            <div class='rm-circle'>{phase}</div>
            <div class='rm-line'></div>
          </div>
          <div class='rm-card'>
            <div style='display:flex;align-items:center;gap:.7rem;margin-bottom:.5rem;flex-wrap:wrap;'>
              <span class='badge b-gold'>{period}</span>
              <span style='font-weight:600;font-size:1.05rem;color:var(--cream);'>{title}</span>
            </div>
            <div style='font-size:.93rem;color:var(--text2);line-height:1.6;'>{desc}</div>
          </div>
        </div>""",
            unsafe_allow_html=True,
        )

    # Schedule heatmap
    st.markdown(
        "<div class='sh'>Weekly schedule</div>", unsafe_allow_html=True
    )
    days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]

    slots = ["6–10 AM", "10 AM–2 PM", "2–6 PM", "6–10 PM", "10 PM–2 AM"]
    first = {"Morning": 0, "Afternoon": 2, "Evening": 3, "Late": 4, "Flexible": 1}[
        schedule.split()[0]
    ]
    grid = np.zeros((5, 7), dtype=int)
    for i in range(hours_week):
        grid[first, i % 7] += 1
    for i in range(study):
        r = [x for x in [1, 2, 0, 3, 4] if x != first][i // 28]
        grid[r, i % 7] -= 1
    labels = [
        [f"{abs(v)}h " + ("gig" if v > 0 else "study") if v else "" for v in row]
        for row in grid
    ]
    st.caption(
        "Peach = gigs · Sage = study. Blank slots are unassigned. Example only, classes are not included."
    )
    fig_sch = go.Figure(
        go.Heatmap(
            x=days,
            y=slots,
            z=grid,
            zmin=-4,
            zmax=4,
            text=labels,
            texttemplate="%{text}",
            textfont=dict(color=CREAM, size=11),
            xgap=4,
            ygap=4,
            colorscale=[
                [0, "#82b69c"],
                [0.375, "#d0e6d6"],
                [0.5, "#f4ebe1"],
                [0.625, "#f3d6be"],
                [1, "#e1a27c"],
            ],
            hovertemplate="%{x} · %{y} %{text}<extra></extra>",
            showscale=False,
        )
    )
    style_fig(fig_sch, "", 300)
    fig_sch.update_yaxes(autorange="reversed")
    fig_sch.update_layout(margin=dict(l=10, r=10, t=10, b=10), xaxis=dict(side="top"))
    chart(fig_sch, width="stretch", config={"displayModeBar": False})

    # Per-skill upskilling path
    st.markdown(
        "<div class='sh'>Skills to develop</div>", unsafe_allow_html=True
    )
    upskill_map = {
        "AI/ML Engineering": [
            "TensorFlow / PyTorch",
            "MLOps",
            "LLM Fine-tuning",
            "Kaggle Competitions",
        ],
        "Python Development": [
            "FastAPI",
            "System Design",
            "Cloud (AWS/GCP)",
            "Open Source",
        ],
        "Web Development": [
            "Next.js 14",
            "TypeScript",
            "Docker / K8s",
            "System Design",
        ],
        "Data Analysis": [
            "Power BI",
            "SQL Advanced",
            "Tableau",
            "Statistical Modelling",
        ],
        "UI/UX Design": [
            "Figma Advanced",
            "Motion Design",
            "Design Systems",
            "User Research",
        ],
        "Video Editing": [
            "After Effects",
            "Colour Grading",
            "Motion Graphics",
            "3D Basics",
        ],
        "Social Media Mgmt": ["Analytics", "Paid Ads", "Content Strategy", "SEO"],
        "Content Creation": [
            "SEO Writing",
            "Email Marketing",
            "AI Tools",
            "Notion Templates",
        ],
        "Graphic Design": [
            "Illustrator",
            "Brand Identity",
            "Print Design",
            "Motion Basics",
        ],
        "Tutoring / Teaching": [
            "Pedagogy",
            "Online Course Creation",
            "LMS Tools",
            "Communication",
        ],
        "Mobile App Dev": [
            "Flutter",
            "React Native",
            "Firebase",
            "App Store Optimisation",
        ],
        "Cybersecurity": [
            "Ethical Hacking",
            "CEH Certification",
            "SIEM Tools",
            "Pen Testing",
        ],
    }
    badge_colors = ["b-gold", "b-teal", "b-coral", "b-slate"]

    for sk in selected_skills:
        g = GIG_DATA[sk]
        skills_list = upskill_map.get(
            sk, ["Communication", "Portfolio Building", "Client Management"]
        )
        st.markdown(
            f"<div style='margin:.85rem 0 .35rem;font-size:.93rem;color:var(--text2);'>"
            f"<span style='font-size:1rem;'>{g['icon']}</span>  <strong style='color:var(--text);'>{sk}</strong></div>",
            unsafe_allow_html=True,
        )
        pills = "".join(
            [
                f"<span class='badge {badge_colors[i % 4]}' style='margin:.15rem;'>◈ {s}</span>"
                for i, s in enumerate(skills_list)
            ]
        )
        st.markdown(
            f"<div style='display:flex;flex-wrap:wrap;gap:.3rem;'>{pills}</div>",
            unsafe_allow_html=True,
        )


with tab7:
    st.markdown(
        "<div class='sh'>Which plan frees up more time?</div>", unsafe_allow_html=True
    )
    st.caption(
        "All methods protect study time and obey the same per-skill limits. Goal mode uses the exact result."
    )
    comparisons = {"Spread": spread, **plans}
    bars = go.Figure()
    for i, skill in enumerate(selected_skills):
        bars.add_bar(
            name=skill,
            x=list(comparisons),
            y=[p[i] for p in comparisons.values()],
            marker_color=GIG_DATA[skill]["color"],
        )
    style_fig(bars, height=325)
    bars.update_layout(
        barmode="stack",
        yaxis_title="Hours / week",
        legend=dict(orientation="h", y=1.18),
    )
    chart(bars, width="stretch")
    result = pd.DataFrame(
        [
            {
                "Method": name,
                "Hours": sum(p),
                "Four weeks (₹)": round(earnings(p, rates)),
                "Shortfall (₹)": max(0, target_income - round(earnings(p, rates))),
            }
            for name, p in comparisons.items()
        ]
    )
    st.dataframe(result, hide_index=True, width="stretch")
    st.write(
        "Hill climbing changes one hour at a time. Genetic search combines and mutates plans for 25 generations. For fixed hourly rates, filling the highest-paying available hours first gives the exact answer."
    )
    st.markdown("<div class='sh'>Your rate sources</div>", unsafe_allow_html=True)
    df = pd.DataFrame(
        [
            {
                "Skill": sk,
                "₹/hour": r,
                "Available hours": cap,
                "Planned hours": h,
                "Four weeks (₹)": skill_breakdown[sk]["income"],
                "Basis": (
                    "Sample median"
                    if skill_level != "Expert"
                    else "Advanced median + 20%"
                )
                if sk in SAMPLE
                else "Illustrative",
            }
            for sk, r, cap, h in zip(selected_skills, rates, caps, chosen)
        ]
    )
    st.dataframe(df, hide_index=True, width="stretch")
    st.download_button(
        "Download my plan",
        df.to_csv(index=False).encode("utf-8-sig"),
        "weekly-plan.csv",
        "text/csv",
    )
    st.markdown(
        "<div class='sh'>Hourly rate ranges · " + level_key + "</div>",
        unsafe_allow_html=True,
    )
    ranges = go.Figure()
    for skill, code in SAMPLE.items():
        row = group.loc[code]
        ranges.add_trace(
            go.Scatter(
                x=[row.low, row["median"], row.high],
                y=[skill] * 3,
                mode="lines+markers",
                line=dict(
                    width=4, color=TEAL if skill in selected_skills else "#ba9789"
                ),
                marker_size=[6, 13, 6],
                name=skill,
                hovertemplate="%{y} · ₹%{x}/h<extra></extra>",
            )
        )
    style_fig(ranges, height=405)
    ranges.update_layout(
        showlegend=False,
        xaxis_title="₹ per hour · 25th percentile, median and 75th percentile",
    )
    chart(ranges, width="stretch")
    st.caption(
        "2,000 sample rows across three experience levels. Skill names are mapped to the closest gig types. Demand and competition are group averages scaled to 100. The sample is not a live jobs feed."
    )
    with st.expander("See all rates and assumptions"):
        st.dataframe(rates_table, hide_index=True)
        st.write(
            "Sample-backed categories: "
            + ", ".join(SAMPLE)
            + ". All other skills and platform scores use illustrative defaults from the original app. Each period assumes four identical weeks."
        )
st.caption("EduWork Balance · Shubhi Khandelwal · NMIMS Indore")
