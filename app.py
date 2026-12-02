
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import time
import html
from datetime import datetime

from nvd_api import get_nvd_data
from epss_api import get_epss_data
from kev_api import get_kev_data
from risk_engine import calculate_risk


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="VulnPrior | Vulnerability Management",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# DESIGN SYSTEM
# ==========================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

.stApp {
    background-color: #F3F6FB;
}

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

[data-testid="stMainBlockContainer"] {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1600px;
}

[data-testid="stSidebar"] {
    background-color: #14243D;
}

[data-testid="stSidebar"] * {
    color: #E2E8F0;
}

[data-testid="stSidebar"] hr {
    border-color: #334155;
}

[data-testid="stSidebar"] [role="radiogroup"] {
    gap: 8px;
}

[data-testid="stSidebar"] label {
    padding: 5px;
}

h1, h2, h3 {
    color: #14243D !important;
    font-weight: 700 !important;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: white !important;
}

.brand {
    font-size: 27px;
    font-weight: 800;
    color: white;
    margin-bottom: 4px;
}

.brand-subtitle {
    font-size: 11px;
    color: #94A3B8;
    letter-spacing: 1.5px;
    margin-bottom: 24px;
}

.section-label {
    color: #94A3B8;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 1.4px;
    margin-top: 15px;
}

.page-title {
    font-size: 30px;
    font-weight: 800;
    color: #14243D;
    margin-bottom: 4px;
}

.page-subtitle {
    color: #64748B;
    font-size: 14px;
    margin-bottom: 24px;
}

.kpi-card {
    background: white;
    border-radius: 15px;
    padding: 20px;
    border: 1px solid #E2E8F0;
    box-shadow: 0 3px 12px rgba(15,23,42,0.04);
    min-height: 145px;
}

.kpi-icon {
    width: 40px;
    height: 40px;
    border-radius: 11px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 20px;
    margin-bottom: 12px;
}

.kpi-value {
    font-size: 34px;
    font-weight: 800;
    line-height: 1.2;
}

.kpi-label {
    color: #64748B;
    font-size: 12px;
    font-weight: 600;
    margin-top: 7px;
}

.stButton > button {
    border-radius: 9px;
    font-weight: 600;
    min-height: 42px;
}

.stButton > button[kind="primary"] {
    background: #2563EB;
    color: white;
    border: none;
}

.stDownloadButton > button {
    background: #2563EB;
    color: white;
    border-radius: 9px;
    border: none;
}

[data-testid="stDataFrame"] {
    border: 1px solid #E2E8F0;
    border-radius: 12px;
}

[data-testid="stExpander"] {
    background: white;
    border-radius: 12px;
    border: 1px solid #E2E8F0;
}

.source-card {
    padding: 12px;
    background: #20334F;
    border-radius: 9px;
    margin-bottom: 8px;
    font-size: 12px;
    color: #E2E8F0;
}

.footer {
    color: #94A3B8;
    font-size: 12px;
    text-align: center;
    padding: 20px;
}

#MainMenu {
    visibility: hidden;
}

footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# COLORS
# ==========================================

COLORS = {
    "blue": "#2563EB",
    "red": "#DC2626",
    "orange": "#EA580C",
    "amber": "#D97706",
    "green": "#059669",
    "purple": "#7C3AED",
    "teal": "#0D9488",
    "navy": "#14243D",
    "grey": "#64748B"
}

PRIORITY_COLORS = {
    "P1 - Critical": "#DC2626",
    "P2 - High": "#EA580C",
    "P3 - Medium": "#D97706",
    "P4 - Low": "#059669",
    "Manual Review": "#64748B"
}


# ==========================================
# HELPER FUNCTIONS
# ==========================================

def page_heading(title, subtitle):
    st.markdown(
        f"""
        <div class="page-title">{title}</div>
        <div class="page-subtitle">{subtitle}</div>
        """,
        unsafe_allow_html=True
    )


def kpi_card(label, value, color, icon):
    st.markdown(
        f"""
        <div class="kpi-card">
            <div class="kpi-icon"
                 style="background:{color}18;color:{color}">
                {icon}
            </div>
            <div class="kpi-value"
                 style="color:{color}">
                {value}
            </div>
            <div class="kpi-label">{label}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


def style_chart(fig, height=340):

    fig.update_layout(
        height=height,
        paper_bgcolor="white",
        plot_bgcolor="white",
        font=dict(
            family="Inter, Arial",
            color="#334155",
            size=12
        ),
        margin=dict(l=25, r=25, t=45, b=30),
        legend=dict(
            orientation="h",
            y=-0.15
        )
    )

    fig.update_xaxes(
        showgrid=False
    )

    fig.update_yaxes(
        gridcolor="#E2E8F0"
    )

    return fig


def highlight_priority(value):

    color = PRIORITY_COLORS.get(
        value, "#64748B"
    )

    return (
        f"color: {color};"
        f"background-color: {color}15;"
        "font-weight: bold;"
    )


def show_register(data):

    styled = data.style.map(
        highlight_priority,
        subset=["Priority"]
    )

    st.dataframe(
        styled,
        use_container_width=True,
        hide_index=True
    )


# ==========================================
# SIDEBAR NAVIGATION
# ==========================================

with st.sidebar:

    st.markdown("""
    <div class="brand">🛡 VulnPrior</div>
    <div class="brand-subtitle">
        SECURITY MANAGEMENT
    </div>
    """, unsafe_allow_html=True)

    st.markdown(
        '<div class="section-label">WORKSPACE</div>',
        unsafe_allow_html=True
    )

    page = st.radio(
        "Navigation",
        [
            "Overview",
            "Vulnerability Register",
            "Asset Inventory",
            "Threat Intelligence",
            "Remediation Center",
            "Reports",
            "Settings"
        ],
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown(
        '<div class="section-label">DATA SOURCES</div>',
        unsafe_allow_html=True
    )

    for source in [
        "NIST National Vulnerability Database",
        "FIRST EPSS",
        "CISA KEV Catalog"
    ]:

        st.markdown(
            f'<div class="source-card">'
            f'◉ {source}</div>',
            unsafe_allow_html=True
        )

    st.divider()

    st.caption("VulnPrior v1.0")
    st.caption("Educational Security Lab")


# ==========================================
# API INTEGRATION
# ==========================================

@st.cache_data(ttl=3600, show_spinner=False)
def enrich_cve(cve_id):

    nvd = get_nvd_data(cve_id)

    # NVD unauthenticated request pacing
    time.sleep(6)

    epss = get_epss_data(cve_id)
    kev = get_kev_data(cve_id)

    return nvd, epss, kev


def run_assessment(df):

    results = []

    progress = st.progress(0)
    status = st.empty()

    for i, (_, row) in enumerate(df.iterrows()):

        cve_id = row["cve_id"]

        status.info(
            f"Retrieving intelligence for {cve_id} "
            f"({i + 1}/{len(df)})"
        )

        nvd, epss, kev = enrich_cve(cve_id)

        cvss = nvd.get("cvss_score")
        epss_score = epss.get("epss_score")
        known_exploited = kev.get("known_exploited")

        risk = calculate_risk(
            cvss=cvss,
            epss=epss_score,
            kev=known_exploited,
            asset_criticality=row["asset_criticality"],
            internet_facing=row["internet_facing"]
        )

        # Preserve urgent known-exploited findings
        # even when other intelligence is unavailable.
        if (
            known_exploited is True
            and row["internet_facing"] == "yes"
        ):
            risk["priority"] = "P1 - Critical"
            risk["sla"] = "24 hours"
            risk["reason"] = (
                "Known exploitation and internet exposure"
            )

        errors = [
            f"{source}: {data['error']}"
            for source, data in [
                ("NVD", nvd),
                ("EPSS", epss),
                ("KEV", kev)
            ]
            if "error" in data
        ]

        kev_status = (
            "Yes" if known_exploited is True
            else "No" if known_exploited is False
            else "Unknown"
        )

        action = kev.get("required_action")

        if not action:
            action = (
                "Verify affected software versions "
                "and consult the vendor security advisory."
            )

        results.append({

            "Asset ID": row["asset_id"],
            "Asset": row["asset_name"],
            "CVE": cve_id,

            "Description": nvd.get(
                "description", "Unavailable"
            ),

            "CVSS": cvss,

            "Severity": nvd.get(
                "severity", "UNKNOWN"
            ),

            "CVSS Version": nvd.get(
                "cvss_version"
            ),

            "EPSS (%)": (
                round(epss_score * 100, 4)
                if epss_score is not None
                else None
            ),

            "EPSS Date": epss.get("date"),

            "KEV Listed": kev_status,

            "KEV Date Added": kev.get(
                "date_added"
            ),

            "CISA Due Date": kev.get(
                "due_date"
            ),

            "Ransomware Use": kev.get(
                "ransomware_use", "Unknown"
            ),

            "Asset Criticality": row[
                "asset_criticality"
            ],

            "Internet Facing": row[
                "internet_facing"
            ],

            "Risk Score": risk["risk_score"],
            "Priority": risk["priority"],
            "Proposed SLA": risk["sla"],
            "Reason": risk["reason"],
            "Remediation": action,
            "API Errors": "; ".join(errors)

        })

        progress.progress(
            (i + 1) / len(df)
        )

    status.success("Vulnerability assessment completed.")

    result_df = pd.DataFrame(results)

    order = {
        "P1 - Critical": 1,
        "Manual Review": 2,
        "P2 - High": 3,
        "P3 - Medium": 4,
        "P4 - Low": 5
    }

    result_df["_order"] = (
        result_df["Priority"].map(order)
    )

    result_df = result_df.sort_values(
        ["_order", "Risk Score"],
        ascending=[True, False]
    ).drop(columns="_order")

    return result_df


# ==========================================
# DATA VALIDATION
# ==========================================

def validate_dataset(df):

    required = [
        "asset_id",
        "asset_name",
        "cve_id",
        "asset_criticality",
        "internet_facing"
    ]

    missing = [
        col for col in required
        if col not in df.columns
    ]

    if missing:
        raise ValueError(
            f"Missing columns: {missing}"
        )

    if df.empty:
        raise ValueError("Dataset is empty.")

    if df[required].isna().any().any():
        raise ValueError(
            "Required fields contain missing values."
        )

    df = df.copy()

    df["cve_id"] = (
        df["cve_id"]
        .astype(str)
        .str.strip()
        .str.upper()
    )

    df["asset_criticality"] = pd.to_numeric(
        df["asset_criticality"],
        errors="coerce"
    )

    df["internet_facing"] = (
        df["internet_facing"]
        .astype(str)
        .str.strip()
        .str.lower()
    )

    if not df["cve_id"].str.fullmatch(
        r"CVE-\d{4}-\d{4,}"
    ).all():
        raise ValueError("Invalid CVE identifier.")

    if not df["asset_criticality"].isin(
        [1, 2, 3, 4, 5]
    ).all():
        raise ValueError(
            "Asset criticality must be 1 to 5."
        )

    if not df["internet_facing"].isin(
        ["yes", "no"]
    ).all():
        raise ValueError(
            "Internet facing must be Yes or No."
        )

    return df


# ==========================================
# OVERVIEW PAGE
# ==========================================

if page == "Overview":

    page_heading(
        "Security Overview",
        "Monitor vulnerability exposure, "
        "exploitation risk and remediation priorities."
    )

    with st.expander(
        "Import vulnerability inventory",
        expanded="results" not in st.session_state
    ):

        uploaded_file = st.file_uploader(
            "Upload vulnerability CSV",
            type=["csv"]
        )

        use_sample = st.checkbox(
            "Use sample vulnerability inventory",
            value=True
        )

        try:

            if uploaded_file is not None:
                df = pd.read_csv(uploaded_file)

            elif use_sample:
                df = pd.read_csv(
                    "vulnerabilities.csv"
                )

            else:
                df = None

            if df is not None:

                df = validate_dataset(df)

                st.dataframe(
                    df,
                    hide_index=True,
                    use_container_width=True
                )

                st.caption(
                    f"{len(df)} vulnerability records"
                )

                if st.button(
                    "Run Risk Assessment",
                    type="primary"
                ):

                    st.session_state.pop(
                        "results", None
                    )

                    st.session_state["results"] = (
                        run_assessment(df)
                    )

                    st.session_state["assessment_time"] = (
                        datetime.now().strftime(
                            "%Y-%m-%d %H:%M:%S"
                        )
                    )

        except Exception as e:
            st.error(str(e))


# ==========================================
# LOAD ASSESSMENT RESULTS
# ==========================================

results = st.session_state.get("results")


# ==========================================
# EXECUTIVE DASHBOARD
# ==========================================

if page == "Overview" and results is not None:

    st.caption(
        "Last assessment: "
        + st.session_state.get(
            "assessment_time", "Unknown"
        )
    )

    total = len(results)

    critical = int(
        (results["Priority"] == "P1 - Critical").sum()
    )

    high = int(
        (results["Priority"] == "P2 - High").sum()
    )

    medium = int(
        (results["Priority"] == "P3 - Medium").sum()
    )

    kev_count = int(
        (results["KEV Listed"] == "Yes").sum()
    )

    assets = results["Asset ID"].nunique()

    cards = [
        ("Total Findings", total, COLORS["blue"], "▦"),
        ("Critical Priority", critical, COLORS["red"], "⚠"),
        ("High Priority", high, COLORS["orange"], "↑"),
        ("Medium Priority", medium, COLORS["amber"], "◈"),
        ("Known Exploited", kev_count, COLORS["purple"], "◎"),
        ("Affected Assets", assets, COLORS["teal"], "▤")
    ]

    columns = st.columns(6)

    for col, item in zip(columns, cards):

        with col:
            kpi_card(*item)

    st.write("")

    incomplete = int(
        (
            results["API Errors"].ne("")
            | results["Risk Score"].isna()
        ).sum()
    )

    if incomplete:
        st.warning(
            f"{incomplete} findings contain incomplete "
            "intelligence. Analyst review is required."
        )

    # Priority distribution

    left, right = st.columns([1.3, 1])

    with left:

        st.subheader("Remediation Priorities")

        priority_counts = (
            results["Priority"]
            .value_counts()
            .rename_axis("Priority")
            .reset_index(name="Count")
        )

        fig = px.bar(
            priority_counts,
            x="Priority",
            y="Count",
            color="Priority",
            color_discrete_map=PRIORITY_COLORS,
            text="Count"
        )

        fig.update_traces(
            marker_line_width=0,
            textposition="outside"
        )

        fig.update_layout(
            showlegend=False,
            xaxis_title=None,
            yaxis_title="Findings"
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

    with right:

        st.subheader("Known Exploitation")

        kev_counts = (
            results["KEV Listed"]
            .value_counts()
            .rename_axis("Status")
            .reset_index(name="Count")
        )

        fig = px.pie(
            kev_counts,
            names="Status",
            values="Count",
            hole=0.72,
            color="Status",
            color_discrete_map={
                "Yes": "#7C3AED",
                "No": "#CBD5E1",
                "Unknown": "#F59E0B"
            }
        )

        fig.add_annotation(
            text=f"<b>{kev_count}</b><br>KEV Listed",
            x=0.5,
            y=0.5,
            showarrow=False,
            font=dict(size=18)
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

    # CVSS vs EPSS

    st.subheader("Severity vs Exploitation Probability")

    chart_data = results.dropna(
        subset=["CVSS", "EPSS (%)"]
    )

    if not chart_data.empty:

        fig = px.scatter(
            chart_data,
            x="CVSS",
            y="EPSS (%)",
            color="Priority",
            size="Asset Criticality",
            hover_name="CVE",
            hover_data=["Asset", "Risk Score"],
            color_discrete_map=PRIORITY_COLORS
        )

        fig.update_layout(
            xaxis_title="CVSS Severity",
            yaxis_title="EPSS Probability (%)"
        )

        fig.update_xaxes(range=[0, 10.5])
        fig.update_yaxes(range=[0, 105])

        st.plotly_chart(
            style_chart(fig, 370),
            use_container_width=True
        )

    else:
        st.info("Insufficient intelligence for this chart.")

    st.subheader("Prioritized Vulnerability Register")

    display_cols = [
        "Asset",
        "CVE",
        "CVSS",
        "EPSS (%)",
        "KEV Listed",
        "Risk Score",
        "Priority",
        "Proposed SLA"
    ]

    show_register(results[display_cols])


# ==========================================
# EMPTY STATE
# ==========================================

elif page not in ["Overview", "Settings"] and results is None:

    st.info(
        "Go to Overview and run a vulnerability "
        "risk assessment first."
    )


# ==========================================
# VULNERABILITY REGISTER
# ==========================================

elif page == "Vulnerability Register":

    page_heading(
        "Vulnerability Register",
        "Search, filter and investigate security findings."
    )

    search = st.text_input(
        "Search by CVE or asset",
        placeholder="Example: CVE-2021-44228"
    )

    selected = st.multiselect(
        "Remediation priority",
        options=results["Priority"].unique().tolist(),
        default=results["Priority"].unique().tolist()
    )

    filtered = results[
        results["Priority"].isin(selected)
    ]

    if search:

        filtered = filtered[
            filtered["CVE"].str.contains(
                search,
                case=False,
                regex=False
            )
            |
            filtered["Asset"].str.contains(
                search,
                case=False,
                regex=False
            )
        ]

    st.caption(f"{len(filtered)} matching findings")

    show_register(
        filtered[[
            "Asset", "CVE", "CVSS",
            "EPSS (%)", "KEV Listed",
            "Risk Score", "Priority",
            "Proposed SLA"
        ]]
    )

    st.subheader("Vulnerability Investigation")

    for _, row in filtered.iterrows():

        with st.expander(
            f"{row['CVE']} | {row['Asset']}"
        ):

            st.write(row["Description"])

            st.write("CVSS:", row["CVSS"])
            st.write("CVSS version:", row["CVSS Version"])
            st.write("EPSS:", row["EPSS (%)"])
            st.write("Risk score:", row["Risk Score"])
            st.write("Priority:", row["Priority"])
            st.write("Reason:", row["Reason"])

            st.link_button(
                "View NVD vulnerability record",
                "https://nvd.nist.gov/vuln/detail/"
                + row["CVE"]
            )

            if row["API Errors"]:
                st.warning(row["API Errors"])


# ==========================================
# ASSET INVENTORY
# ==========================================

elif page == "Asset Inventory":

    page_heading(
        "Asset Inventory",
        "Review affected systems and business criticality."
    )

    c1, c2, c3 = st.columns(3)

    with c1:
        kpi_card(
            "Affected Assets",
            results["Asset ID"].nunique(),
            COLORS["blue"],
            "▤"
        )

    with c2:
        kpi_card(
            "Internet-Facing Assets",
            results.loc[
                results["Internet Facing"] == "yes",
                "Asset ID"
            ].nunique(),
            COLORS["orange"],
            "◎"
        )

    with c3:
        kpi_card(
            "Critical Business Assets",
            results.loc[
                results["Asset Criticality"] == 5,
                "Asset ID"
            ].nunique(),
            COLORS["red"],
            "⚠"
        )

    st.write("")

    inventory = results.groupby(
        ["Asset ID", "Asset"],
        as_index=False
    ).agg({
        "CVE": "count",
        "Asset Criticality": "max",
        "Risk Score": "max"
    }).rename(columns={
        "CVE": "Vulnerability Records",
        "Risk Score": "Maximum Risk Score"
    })

    st.dataframe(
        inventory,
        hide_index=True,
        use_container_width=True
    )

    fig = px.bar(
        inventory,
        x="Maximum Risk Score",
        y="Asset",
        orientation="h",
        color="Maximum Risk Score",
        color_continuous_scale=[
            "#059669",
            "#F59E0B",
            "#DC2626"
        ],
        range_color=[0, 100]
    )

    st.plotly_chart(
        style_chart(fig, 450),
        use_container_width=True
    )


# ==========================================
# THREAT INTELLIGENCE
# ==========================================

elif page == "Threat Intelligence":

    page_heading(
        "Threat Intelligence",
        "Exploitation intelligence from FIRST and CISA."
    )

    kev_results = results[
        results["KEV Listed"] == "Yes"
    ]

    c1, c2, c3 = st.columns(3)

    with c1:
        kpi_card(
            "KEV Listed Findings",
            len(kev_results),
            COLORS["purple"],
            "◎"
        )

    with c2:
        kpi_card(
            "Known Ransomware Use",
            int(
                (results["Ransomware Use"] == "Known").sum()
            ),
            COLORS["red"],
            "⚠"
        )

    with c3:
        kpi_card(
            "EPSS Above 50%",
            int(
                (results["EPSS (%)"] > 50).sum()
            ),
            COLORS["orange"],
            "↑"
        )

    st.subheader("Known Exploited Vulnerabilities")

    st.dataframe(
        kev_results[[
            "CVE",
            "Asset",
            "EPSS (%)",
            "KEV Date Added",
            "Ransomware Use",
            "CISA Due Date"
        ]],
        hide_index=True,
        use_container_width=True
    )

    st.caption(
        "CISA due dates apply to covered US federal "
        "agencies and are not this lab's internal SLAs."
    )

    st.subheader("Exploitation Probability")

    fig = px.bar(
        results.dropna(subset=["EPSS (%)"]),
        x="EPSS (%)",
        y="CVE",
        orientation="h",
        color="EPSS (%)",
        color_continuous_scale=[
            "#0D9488",
            "#F59E0B",
            "#DC2626"
        ],
        range_color=[0, 100]
    )

    st.plotly_chart(
        style_chart(fig, 450),
        use_container_width=True
    )


# ==========================================
# REMEDIATION CENTER
# ==========================================

elif page == "Remediation Center":

    page_heading(
        "Remediation Center",
        "Prioritized actions and proposed remediation targets."
    )

    st.dataframe(
        results[[
            "CVE",
            "Asset",
            "Priority",
            "Risk Score",
            "Proposed SLA"
        ]].style.map(
            highlight_priority,
            subset=["Priority"]
        ),
        hide_index=True,
        use_container_width=True
    )

    st.subheader("Recommended Actions")

    for _, row in results.iterrows():

        with st.expander(
            f"{row['Priority']} | "
            f"{row['CVE']} | {row['Asset']}"
        ):

            st.write(
                "Priority reason:",
                row["Reason"]
            )

            st.write(
                "Proposed SLA:",
                row["Proposed SLA"]
            )

            st.write(
                "Remediation:",
                row["Remediation"]
            )

            st.write(
                "Verification:",
                "Confirm affected software version, "
                "apply approved remediation and rescan."
            )

            if row["API Errors"]:
                st.warning(row["API Errors"])


# ==========================================
# REPORTS
# ==========================================

elif page == "Reports":

    page_heading(
        "Assessment Reports",
        "Export vulnerability findings and remediation plans."
    )

    st.subheader("Complete Assessment Report")

    st.write(
        "Includes CVE intelligence, asset context, "
        "risk scores, priorities and remediation guidance."
    )

    st.download_button(
        "Download Complete Assessment CSV",
        data=results.to_csv(index=False).encode("utf-8"),
        file_name="vulnerability_assessment_report.csv",
        mime="text/csv"
    )

    st.divider()

    st.subheader("Critical Vulnerability Report")

    critical_df = results[
        results["Priority"] == "P1 - Critical"
    ]

    st.download_button(
        "Download Critical Findings CSV",
        data=critical_df.to_csv(index=False).encode("utf-8"),
        file_name="critical_vulnerabilities.csv",
        mime="text/csv"
    )

    st.divider()

    st.subheader("Remediation Action Plan")

    remediation_df = results[[
        "Asset",
        "CVE",
        "Risk Score",
        "Priority",
        "Proposed SLA",
        "Reason",
        "Remediation"
    ]]

    st.download_button(
        "Download Remediation Plan CSV",
        data=remediation_df.to_csv(index=False).encode("utf-8"),
        file_name="remediation_action_plan.csv",
        mime="text/csv"
    )


# ==========================================
# SETTINGS AND METHODOLOGY
# ==========================================

elif page == "Settings":

    page_heading(
        "Settings & Methodology",
        "Risk model, data sources and assessment policies."
    )

    weights = pd.DataFrame({
        "Risk Factor": [
            "CVSS Severity",
            "EPSS Probability",
            "KEV Membership",
            "Asset Criticality",
            "Internet Exposure"
        ],
        "Weight (%)": [30, 25, 25, 15, 5]
    })

    fig = px.pie(
        weights,
        names="Risk Factor",
        values="Weight (%)",
        hole=0.6,
        color_discrete_sequence=[
            "#2563EB",
            "#7C3AED",
            "#DC2626",
            "#0D9488",
            "#F59E0B"
        ]
    )

    st.plotly_chart(
        style_chart(fig, 400),
        use_container_width=True
    )

    st.subheader("Remediation Policy")

    st.table(pd.DataFrame({
        "Priority": [
            "P1 - Critical",
            "P2 - High",
            "P3 - Medium",
            "P4 - Low"
        ],
        "Risk Score": [
            "80-100",
            "60 to below 80",
            "40 to below 60",
            "Below 40"
        ],
        "Proposed SLA": [
            "24 hours",
            "7 days",
            "30 days",
            "90 days"
        ]
    }))

    st.info(
        "Priority override: KEV-listed vulnerabilities "
        "on internet-facing assets receive P1 priority."
    )

    st.warning(
        "Risk weights and remediation SLAs are custom "
        "educational policies, not official standards."
    )

    st.subheader("Data Sources")

    st.markdown(
        "- [NIST NVD](https://nvd.nist.gov/)\n"
        "- [FIRST EPSS](https://www.first.org/epss/)\n"
        "- [CISA KEV](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)"
    )

    if st.button("Clear Assessment and API Cache"):

        st.cache_data.clear()

        from kev_api import load_kev_catalog
        load_kev_catalog.cache_clear()

        st.session_state.pop("results", None)
        st.session_state.pop("assessment_time", None)

        st.success("Assessment and cache cleared.")


# ==========================================
# FOOTER
# ==========================================

st.markdown("""
<div class="footer">
    VulnPrior v1.0 |
    Risk-Based Vulnerability Management |
    Educational Security Project
</div>
""", unsafe_allow_html=True)
