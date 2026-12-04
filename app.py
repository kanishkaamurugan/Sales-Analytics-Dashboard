
import streamlit as st
import pandas as pd
import plotly.express as px

# =====================================
# PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="Sales Analytics Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =====================================
# DYNAMIC THEME DESIGN
# =====================================

st.markdown("""
<style>

/* Main application */
.stApp {
    background-color: var(--background-color);
    color: var(--text-color);
}

.block-container {
    max-width: 1450px;
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: var(--secondary-background-color);
    border-right: 1px solid var(--primary-color);
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label {
    color: var(--text-color) !important;
}

/* Headings */
h1, h2, h3, p, label {
    color: var(--text-color);
}

/* Dashboard header */
.dashboard-header {
    background: var(--secondary-background-color);
    border-left: 5px solid var(--primary-color);
    padding: 28px;
    border-radius: 14px;
    margin-bottom: 25px;
}

.dashboard-header h1 {
    color: var(--text-color) !important;
    font-size: 34px;
}

.dashboard-header p {
    color: var(--text-color) !important;
    opacity: 0.8;
}

/* KPI cards */
[data-testid="stMetric"] {
    background-color: var(--secondary-background-color);
    padding: 20px;
    border-radius: 14px;
    border: 1px solid var(--primary-color);
}

/* Metric labels and values */
[data-testid="stMetricLabel"] {
    color: var(--text-color) !important;
}

[data-testid="stMetricValue"] {
    color: var(--primary-color) !important;
}

/* Chart containers */
[data-testid="stPlotlyChart"] {
    background-color: var(--secondary-background-color);
    padding: 10px;
    border-radius: 14px;
}

/* Footer */
.footer {
    text-align: center;
    color: var(--text-color);
    opacity: 0.7;
    padding: 15px;
}

/* Download button */
.stDownloadButton button {
    background-color: var(--primary-color);
    color: white;
    border-radius: 8px;
    border: none;
    padding: 10px 20px;
}

.stDownloadButton button:hover {
    opacity: 0.85;
    color: white;
}

</style>
""", unsafe_allow_html=True)


# =====================================
# LOAD DATASET
# =====================================

@st.cache_data
def load_data():
    df = pd.read_csv(
        "SampleSuperstore.csv",
        encoding="latin1"
    )
    df.columns = df.columns.str.strip()
    return df

df = load_data()


# =====================================
# DASHBOARD HEADER
# =====================================

st.markdown("""
<div class="dashboard-header">
    <h1>📊 Sales Analytics Dashboard</h1>
    <p>
        Business Intelligence |
        Superstore Sales Performance Analysis
    </p>
</div>
""", unsafe_allow_html=True)


# =====================================
# SIDEBAR FILTERS
# =====================================

st.sidebar.title("🎯 Dashboard Filters")

st.sidebar.caption(
    "Customize your sales analysis"
)

categories = st.sidebar.multiselect(
    "Select Category",
    sorted(df["Category"].dropna().unique()),
    default=sorted(df["Category"].dropna().unique())
)

regions = st.sidebar.multiselect(
    "Select Region",
    sorted(df["Region"].dropna().unique()),
    default=sorted(df["Region"].dropna().unique())
)

segments = st.sidebar.multiselect(
    "Select Segment",
    sorted(df["Segment"].dropna().unique()),
    default=sorted(df["Segment"].dropna().unique())
)

st.sidebar.markdown("---")

st.sidebar.info(
    "Use filters to explore sales performance."
)


# =====================================
# FILTER DATA
# =====================================

filtered_df = df[
    (df["Category"].isin(categories)) &
    (df["Region"].isin(regions)) &
    (df["Segment"].isin(segments))
]

if filtered_df.empty:
    st.warning("No data available for selected filters.")
    st.stop()


# =====================================
# KPI METRICS
# =====================================

st.subheader("📌 Key Performance Indicators")

total_sales = filtered_df["Sales"].sum()
total_profit = filtered_df["Profit"].sum()
total_quantity = filtered_df["Quantity"].sum()
total_records = len(filtered_df)

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "💰 Total Sales",
        f"${total_sales:,.2f}"
    )

with col2:
    st.metric(
        "📈 Total Profit",
        f"${total_profit:,.2f}"
    )

with col3:
    st.metric(
        "📦 Total Quantity",
        f"{total_quantity:,}"
    )

with col4:
    st.metric(
        "📋 Total Records",
        f"{total_records:,}"
    )

st.markdown("---")


# =====================================
# CHART COLOURS
# =====================================

chart_colors = [
    "#3B82F6",
    "#10B981",
    "#F59E0B",
    "#A78BFA",
    "#F472B6"
]

# Transparent backgrounds allow
# Streamlit's selected theme to show through.

chart_layout = dict(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    margin=dict(
        l=20,
        r=20,
        t=60,
        b=20
    )
)


# =====================================
# CATEGORY-WISE SALES
# =====================================

st.subheader("📊 Sales Performance Analysis")

col1, col2 = st.columns(2)

category_sales = (
    filtered_df.groupby(
        "Category",
        as_index=False
    )["Sales"].sum()
)

fig1 = px.bar(
    category_sales,
    x="Category",
    y="Sales",
    color="Category",
    text_auto=".2s",
    color_discrete_sequence=chart_colors,
    title="Category-wise Sales"
)

fig1.update_layout(**chart_layout)

with col1:
    st.plotly_chart(
        fig1,
        use_container_width=True,
        theme="streamlit"
    )


# =====================================
# REGION-WISE SALES
# =====================================

region_sales = (
    filtered_df.groupby(
        "Region",
        as_index=False
    )["Sales"].sum()
)

fig2 = px.pie(
    region_sales,
    names="Region",
    values="Sales",
    hole=0.55,
    color_discrete_sequence=chart_colors,
    title="Regional Sales Distribution"
)

fig2.update_traces(
    textinfo="percent+label"
)

fig2.update_layout(**chart_layout)

with col2:
    st.plotly_chart(
        fig2,
        use_container_width=True,
        theme="streamlit"
    )

st.markdown("---")


# =====================================
# SUB-CATEGORY ANALYSIS
# =====================================

st.subheader("🏆 Sub-Category Performance")

subcategory_sales = (
    filtered_df.groupby(
        "Sub-Category",
        as_index=False
    )["Sales"]
    .sum()
    .sort_values("Sales", ascending=True)
)

fig3 = px.bar(
    subcategory_sales,
    x="Sales",
    y="Sub-Category",
    orientation="h",
    color="Sales",
    color_continuous_scale="Blues",
    title="Sales by Sub-Category"
)

fig3.update_layout(
    **chart_layout,
    yaxis={"categoryorder": "total ascending"},
    coloraxis_showscale=False
)

st.plotly_chart(
    fig3,
    use_container_width=True,
    theme="streamlit"
)

st.markdown("---")


# =====================================
# PROFIT ANALYSIS
# =====================================

st.subheader("💹 Profit Analysis")

col1, col2 = st.columns(2)

category_profit = (
    filtered_df.groupby(
        "Category",
        as_index=False
    )["Profit"].sum()
)

fig4 = px.bar(
    category_profit,
    x="Category",
    y="Profit",
    color="Category",
    text_auto=".2s",
    color_discrete_sequence=chart_colors,
    title="Category-wise Profit"
)

fig4.update_layout(**chart_layout)

with col1:
    st.plotly_chart(
        fig4,
        use_container_width=True,
        theme="streamlit"
    )


# =====================================
# DISCOUNT ANALYSIS
# =====================================

fig5 = px.scatter(
    filtered_df,
    x="Discount",
    y="Profit",
    color="Category",
    size="Sales",
    hover_data=[
        "Sub-Category",
        "Region"
    ],
    color_discrete_sequence=chart_colors,
    title="Discount vs Profit Analysis"
)

fig5.update_layout(**chart_layout)

with col2:
    st.plotly_chart(
        fig5,
        use_container_width=True,
        theme="streamlit"
    )

st.markdown("---")


# =====================================
# DETAILED SALES DATA
# =====================================

st.subheader("📄 Detailed Sales Records")

st.caption(
    f"Showing {len(filtered_df):,} records"
)

st.dataframe(
    filtered_df,
    use_container_width=True,
    height=400
)


# =====================================
# DOWNLOAD DATA
# =====================================

csv = filtered_df.to_csv(
    index=False
).encode("utf-8")

st.download_button(
    label="⬇️ Download Filtered Sales Data",
    data=csv,
    file_name="filtered_sales_data.csv",
    mime="text/csv"
)


# =====================================
# FOOTER
# =====================================

st.markdown("---")

st.markdown("""
<div class="footer">
    Sales Analytics Dashboard<br>
    Developed using Python, Pandas,
    Streamlit and Plotly
</div>
""", unsafe_allow_html=True)

st.success("Dashboard loaded successfully!")
