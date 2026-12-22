import streamlit as st
import pandas as pd
import plotly.express as px

from database import connect_database, create_table
from generate_data import generate_history

st.set_page_config(
    page_title="Manufacturing Intelligence",
    page_icon="🏭",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>

.stApp {
    background-color: #0B1120;
    color: #F1F5F9;
}

[data-testid="stSidebar"] {
    background-color: #111827;
}

[data-testid="stMetric"] {
    background-color: #172033;
    border: 1px solid #293548;
    border-radius: 14px;
    padding: 22px;
}

[data-testid="stMetricValue"] {
    color: #38BDF8;
    font-weight: 700;
}

h1, h2, h3 {
    color: #F8FAFC;
}

</style>
""", unsafe_allow_html=True)

st.title("Manufacturing Intelligence")

st.caption(
    "OPERATIONS ANALYTICS  |  PRODUCTION MONITORING  |  SIMULATED DATA"
)

st.divider()
@st.cache_resource
def initialize_database():

    create_table()

    connection = connect_database()

    try:
        cursor = connection.execute(
            "SELECT COUNT(*) FROM production"
        )

        record_count = cursor.fetchone()[0]

    finally:
        connection.close()

    if record_count == 0:
        generate_history()

    return True


initialize_database()
connection = connect_database()

try:
    df = pd.read_sql_query(
        "SELECT * FROM production",
        connection
    )
finally:
    connection.close()

if df.empty:
    st.warning("No production data available. Run main.py first.")
    st.stop()

    st.sidebar.title("Operations")

st.sidebar.caption("DASHBOARD FILTERS")

selected_date = st.sidebar.selectbox(
    "Production Date",
    sorted(df["production_date"].unique(), reverse=True)
)

available_lines = sorted(df["line_name"].unique())

selected_lines = st.sidebar.multiselect(
    "Production Lines",
    available_lines,
    default=available_lines
)

filtered_df = df[
    (df["line_name"].isin(selected_lines)) &
    (df["production_date"] == selected_date)
].copy()

# Calculate manufacturing KPIs

total_produced = filtered_df["produced"].sum()
total_target = filtered_df["target"].sum()
total_defects = filtered_df["defects"].sum()
total_downtime = filtered_df["downtime"].sum()

attainment = (
    total_produced / total_target * 100
    if total_target > 0 else None
)

defect_rate = (
    total_defects / total_produced * 100
    if total_produced > 0 else None
)

production_gap = total_produced - total_target

# Executive dashboard

st.subheader("Executive Overview")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        label="Total Production",
        value=f"{total_produced:,.0f}",
        delta=f"{production_gap:+,.0f} vs target"
    )

with col2:
    st.metric(
        label="Target Attainment",
        value=f"{attainment:.2f}%" if attainment is not None else "N/A"
    )

with col3:
    st.metric(
        label="Equipment Downtime",
        value=f"{total_downtime:,.0f} min"
    )

with col4:
    st.metric(
        label="Defect Rate",
        value=f"{defect_rate:.2f}%" if defect_rate is not None else "N/A"
    )

st.divider()

left, right = st.columns(2)

with left:

    st.subheader("Production vs Target")

    fig = px.bar(
        filtered_df,
        x="line_name",
        y=["produced", "target"],
        barmode="group",
        color_discrete_sequence=[
            "#38BDF8",
            "#475569"
        ],
        labels={
            "line_name": "",
            "value": "Units",
            "variable": ""
        }
    )

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#0B1120",
        plot_bgcolor="#0B1120",
        height=380,
        legend=dict(orientation="h", y=1.15),
        margin=dict(l=20, r=20, t=50, b=20)
    )

    fig.update_yaxes(gridcolor="#1E293B")

    st.plotly_chart(fig, width="stretch", theme=None)


with right:

    st.subheader("Equipment Downtime")

    fig2 = px.bar(
        filtered_df.sort_values("downtime"),
        x="downtime",
        y="line_name",
        orientation="h",
        color="downtime",
        text="downtime",
        color_continuous_scale=[
            "#10B981",
            "#F59E0B",
            "#EF4444"
        ],
        labels={
            "downtime": "Minutes",
            "line_name": ""
        }
    )

    fig2.update_layout(
        template="plotly_dark",
        paper_bgcolor="#0B1120",
        plot_bgcolor="#0B1120",
        height=380,
        coloraxis_showscale=False,
        margin=dict(l=20, r=20, t=50, b=20)
    )

    fig2.update_xaxes(gridcolor="#1E293B")

    st.plotly_chart(fig2, width="stretch", theme=None)

st.divider()

left2, right2 = st.columns(2)

with left2:

    st.subheader("Quality Control")

    good_units = total_produced - total_defects

    fig3 = px.pie(
        names=["Good Units", "Defective Units"],
        values=[good_units, total_defects],
        hole=0.75,
        color_discrete_sequence=[
            "#10B981",
            "#EF4444"
        ]
    )

    quality_rate = (
        100 - defect_rate
        if defect_rate is not None else None
    )

    fig3.update_layout(
        template="plotly_dark",
        paper_bgcolor="#0B1120",
        height=350,
        annotations=[
            dict(
                text=(
                    f"{quality_rate:.2f}%"
                    if quality_rate is not None else "N/A"
                ),
                font_size=30,
                showarrow=False
            )
        ]
    )

    st.plotly_chart(fig3, width="stretch", theme=None)


with right2:

    st.subheader("Production Attainment")

    filtered_df["Attainment"] = (
        filtered_df["produced"] /
        filtered_df["target"].replace(0, float("nan")) * 100
    ).round(2)

    for _, row in filtered_df.iterrows():

        value = row["Attainment"]

        if pd.isna(value):
            st.write(f"{row['line_name']} — N/A")
            continue

        if value >= 100:
            status = "🟢"

        elif value >= 95:
            status = "🟡"

        else:
            status = "🔴"

        st.write(
            f"{status} **{row['line_name']}** — {value:.2f}%"
        )

        st.progress(min(max(value / 100, 0.0), 1.0))

        st.divider()

st.subheader("Production Line Performance")

st.dataframe(
    filtered_df[
        [
            "line_name",
            "target",
            "produced",
            "defects",
            "downtime",
            "Attainment"
        ]
    ],
    column_config={
        "line_name": "Production Line",
        "target": "Target",
        "produced": "Actual Production",
        "defects": "Defective Units",
        "downtime": "Downtime (min)",
        "Attainment": st.column_config.NumberColumn(
            "Attainment",
            format="%.2f%%"
        )
    },
    width="stretch",
    hide_index=True
)

st.download_button(
    label="Download Production Report",
    data=filtered_df.to_csv(index=False),
    file_name="manufacturing_report.csv",
    mime="text/csv"
)

st.caption("Manufacturing Intelligence | Developed by Sergio Hernandez")

st.divider()

st.header("Historical Performance Analytics")

st.caption(
    "Analyze manufacturing performance across multiple production periods."
)

df["production_date"] = pd.to_datetime(df["production_date"])

period = st.selectbox(
    "Reporting Period",
    [7, 14, 30, 60, 90],
    index=2,
    format_func=lambda x: f"Last {x} Days"
)

end_date = pd.to_datetime(selected_date)

start_date = end_date - pd.Timedelta(days=period - 1)

historical_df = df[
    (df["production_date"] >= start_date) &
    (df["production_date"] <= end_date) &
    (df["line_name"].isin(selected_lines))
].copy()

historical_production = historical_df["produced"].sum()

historical_target = historical_df["target"].sum()

historical_downtime = historical_df["downtime"].sum()

historical_defects = historical_df["defects"].sum()

historical_attainment = (
    historical_production / historical_target * 100
    if historical_target > 0 else None
)

historical_quality = (
    (historical_production - historical_defects)
    / historical_production * 100
    if historical_production > 0 else None
)

days_available = historical_df["production_date"].nunique()

st.caption(f"Showing {days_available} days of available data")

kpi1, kpi2, kpi3, kpi4 = st.columns(4)

kpi1.metric(
    "Period Production",
    f"{historical_production:,.0f}"
)

kpi2.metric(
    "Target Attainment",
    f"{historical_attainment:.2f}%"
    if historical_attainment is not None else "N/A"
)

kpi3.metric(
    "Downtime Hours",
    f"{historical_downtime / 60:,.1f}"
)

kpi4.metric(
    "Quality Yield",
    f"{historical_quality:.2f}%"
    if historical_quality is not None else "N/A"
)

daily_production = historical_df.groupby(
    "production_date",
    as_index=False
)[["produced", "target"]].sum()

st.subheader("Production Performance Over Time")

trend_chart = px.line(
    daily_production,
    x="production_date",
    y=["produced", "target"],
    color_discrete_sequence=[
        "#38BDF8",
        "#F59E0B"
    ],
    labels={
        "production_date": "",
        "value": "Units Produced",
        "variable": ""
    }
)

trend_chart.update_layout(
    template="plotly_dark",
    paper_bgcolor="#0B1120",
    plot_bgcolor="#0B1120",
    height=420,
    hovermode="x unified",
    legend=dict(
        orientation="h",
        y=1.15
    ),
    margin=dict(l=20, r=20, t=60, b=20)
)

trend_chart.update_traces(
    line=dict(width=3)
)

trend_chart.update_yaxes(
    gridcolor="#1E293B"
)

trend_chart.update_traces(
    line_dash="dash",
    selector=dict(name="target")
)

st.plotly_chart(
    trend_chart,
    width="stretch",
    theme=None
)

chart1, chart2 = st.columns(2)

with chart1:

    st.subheader("Equipment Downtime")

    downtime_chart = px.line(
        historical_df.sort_values("production_date"),
        x="production_date",
        y="downtime",
        color="line_name",
        color_discrete_sequence=[
            "#38BDF8",
            "#EF4444",
            "#10B981",
            "#F59E0B"
        ],
        labels={
            "production_date": "",
            "downtime": "Minutes",
            "line_name": ""
        }
    )

    downtime_chart.update_layout(
        template="plotly_dark",
        paper_bgcolor="#0B1120",
        plot_bgcolor="#0B1120",
        height=400,
        hovermode="x unified",
        legend=dict(orientation="h")
    )

    downtime_chart.update_yaxes(
        gridcolor="#1E293B"
    )

    st.plotly_chart(
        downtime_chart,
        width="stretch",
        theme=None
    )


with chart2:

    st.subheader("Quality Performance")

    historical_df["Defect Rate"] = (
        historical_df["defects"] /
        historical_df["produced"].replace(0, float("nan"))
        * 100
    ).round(2)

    quality_chart = px.line(
        historical_df.sort_values("production_date"),
        x="production_date",
        y="Defect Rate",
        color="line_name",
        color_discrete_sequence=[
            "#38BDF8",
            "#EF4444",
            "#10B981",
            "#F59E0B"
        ],
        labels={
            "production_date": "",
            "Defect Rate": "Defect Rate (%)",
            "line_name": ""
        }
    )

    quality_chart.add_hline(
        y=3,
        line_dash="dash",
        line_color="#EF4444",
        annotation_text="Quality Threshold"
    )

    quality_chart.update_layout(
        template="plotly_dark",
        paper_bgcolor="#0B1120",
        plot_bgcolor="#0B1120",
        height=400,
        hovermode="x unified",
        legend=dict(orientation="h")
    )

    quality_chart.update_yaxes(
        gridcolor="#1E293B"
    )

    st.plotly_chart(
        quality_chart,
        width="stretch",
        theme=None
    )

    st.divider()

st.header("Operational Intelligence")

line_summary = historical_df.groupby(
    "line_name",
    as_index=False
).agg(
    Total_Production=("produced", "sum"),
    Total_Target=("target", "sum"),
    Total_Downtime=("downtime", "sum"),
    Total_Defects=("defects", "sum")
)

line_summary["Attainment"] = (
    line_summary["Total_Production"] /
    line_summary["Total_Target"].replace(0, float("nan"))
    * 100
).round(2)

line_summary["Defect_Rate"] = (
    line_summary["Total_Defects"] /
    line_summary["Total_Production"].replace(0, float("nan"))
    * 100
).round(2)

line_summary["Production_Gap"] = (
    line_summary["Total_Target"] -
    line_summary["Total_Production"]
)

worst_line = line_summary.sort_values(
    "Attainment"
).iloc[0]

best_line = line_summary.sort_values(
    "Attainment",
    ascending=False
).iloc[0]

highest_downtime = line_summary.sort_values(
    "Total_Downtime",
    ascending=False
).iloc[0]

insight1, insight2, insight3 = st.columns(3)

with insight1:

    st.warning(
        f"**Lowest Production Attainment**\n\n"
        f"{worst_line['line_name']}\n\n"
        f"{worst_line['Attainment']:.2f}% of target"
    )

with insight2:

    st.success(
        f"**Highest Production Attainment**\n\n"
        f"{best_line['line_name']}\n\n"
        f"{best_line['Attainment']:.2f}% of target"
    )

with insight3:

    st.error(
        f"**Highest Equipment Downtime**\n\n"
        f"{highest_downtime['line_name']}\n\n"
        f"{highest_downtime['Total_Downtime']:,.0f} minutes"
    )

    st.subheader("Recommended Management Actions")

for _, row in line_summary.iterrows():

    if row["Attainment"] < 90:

        st.error(
            f"{row['line_name']} requires a production "
            f"bottleneck investigation."
        )

    elif row["Attainment"] < 95:

        st.warning(
            f"{row['line_name']} requires a review "
            f"of production efficiency."
        )

    else:

        st.success(
            f"{row['line_name']} is meeting the minimum "
            f"production performance threshold."
        )

    if row["Defect_Rate"] > 3:

        st.warning(
            f"{row['line_name']} exceeds the simulated "
            f"quality threshold of 3%."
        )

        st.subheader("Historical Manufacturing Summary")

st.dataframe(
    line_summary,
    width="stretch",
    hide_index=True,
    column_config={
        "line_name": "Production Line",
        "Total_Production": "Units Produced",
        "Total_Target": "Target",
        "Total_Downtime": "Downtime (min)",
        "Total_Defects": "Defects",
        "Attainment": st.column_config.NumberColumn(
            "Attainment",
            format="%.2f%%"
        ),
        "Defect_Rate": st.column_config.NumberColumn(
            "Defect Rate",
            format="%.2f%%"
        ),
        "Production_Gap": "Production Gap"
    }
)

st.download_button(
    label="Download Historical Analysis",
    data=line_summary.to_csv(index=False),
    file_name="historical_analysis.csv",
    mime="text/csv"
)

