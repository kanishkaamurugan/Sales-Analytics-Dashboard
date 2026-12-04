
import streamlit as st
import pandas as pd
import plotly.express as px

# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="Sales Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

# --------------------------------
# CUSTOM DESIGN
# --------------------------------

st.title("📊 Sales Analytics Dashboard")
st.markdown("### Interactive Superstore Sales Performance Analysis")
st.markdown("---")

# --------------------------------
# LOAD DATASET
# --------------------------------

@st.cache_data
def load_data():
    df = pd.read_csv(
        "SampleSuperstore.csv",
        encoding="latin1"
    )
    df.columns = df.columns.str.strip()
    return df

df = load_data()

# --------------------------------
# SIDEBAR FILTERS
# --------------------------------

st.sidebar.title("🎯 Dashboard Filters")

categories = st.sidebar.multiselect(
    "Select Category",
    df["Category"].unique(),
    default=df["Category"].unique()
)

regions = st.sidebar.multiselect(
    "Select Region",
    df["Region"].unique(),
    default=df["Region"].unique()
)

segments = st.sidebar.multiselect(
    "Select Segment",
    df["Segment"].unique(),
    default=df["Segment"].unique()
)

# --------------------------------
# FILTER DATA
# --------------------------------

filtered_df = df[
    (df["Category"].isin(categories)) &
    (df["Region"].isin(regions)) &
    (df["Segment"].isin(segments))
]

if filtered_df.empty:
    st.warning("No data available for the selected filters.")
    st.stop()

# --------------------------------
# KPI METRICS
# --------------------------------

st.subheader("📌 Key Performance Indicators")

col1, col2, col3, col4 = st.columns(4)

total_sales = filtered_df["Sales"].sum()
total_profit = filtered_df["Profit"].sum()
total_quantity = filtered_df["Quantity"].sum()
total_records = len(filtered_df)

col1.metric(
    "💰 Total Sales",
    f"${total_sales:,.2f}"
)

col2.metric(
    "📈 Total Profit",
    f"${total_profit:,.2f}"
)

col3.metric(
    "📦 Total Quantity",
    f"{total_quantity:,}"
)

col4.metric(
    "📋 Total Records",
    f"{total_records:,}"
)

st.markdown("---")

# --------------------------------
# CATEGORY-WISE SALES
# --------------------------------

st.subheader("📊 Category-wise Sales")

category_sales = (
    filtered_df.groupby("Category", as_index=False)["Sales"]
    .sum()
)

fig1 = px.bar(
    category_sales,
    x="Category",
    y="Sales",
    color="Category",
    text_auto=".2s",
    title="Sales by Product Category"
)

fig1.update_layout(
    template="plotly_dark",
    xaxis_title="Category",
    yaxis_title="Total Sales"
)

st.plotly_chart(fig1, use_container_width=True)

# --------------------------------
# REGION-WISE SALES
# --------------------------------

st.subheader("🌍 Region-wise Sales")

region_sales = (
    filtered_df.groupby("Region", as_index=False)["Sales"]
    .sum()
)

fig2 = px.pie(
    region_sales,
    names="Region",
    values="Sales",
    hole=0.4,
    title="Sales Distribution by Region"
)

fig2.update_layout(template="plotly_dark")

st.plotly_chart(fig2, use_container_width=True)

# --------------------------------
# SUB-CATEGORY ANALYSIS
# --------------------------------

st.subheader("🏆 Sub-Category Performance")

subcategory_sales = (
    filtered_df.groupby("Sub-Category", as_index=False)["Sales"]
    .sum()
    .sort_values("Sales", ascending=False)
)

fig3 = px.bar(
    subcategory_sales,
    x="Sales",
    y="Sub-Category",
    orientation="h",
    color="Sales",
    title="Sales by Sub-Category"
)

fig3.update_layout(
    template="plotly_dark",
    yaxis={"categoryorder": "total ascending"}
)

st.plotly_chart(fig3, use_container_width=True)

# --------------------------------
# PROFIT ANALYSIS
# --------------------------------

st.subheader("💹 Category-wise Profit")

category_profit = (
    filtered_df.groupby("Category", as_index=False)["Profit"]
    .sum()
)

fig4 = px.bar(
    category_profit,
    x="Category",
    y="Profit",
    color="Category",
    title="Profit by Category"
)

fig4.update_layout(template="plotly_dark")

st.plotly_chart(fig4, use_container_width=True)

# --------------------------------
# DISCOUNT ANALYSIS
# --------------------------------

st.subheader("🏷️ Discount vs Profit")

fig5 = px.scatter(
    filtered_df,
    x="Discount",
    y="Profit",
    color="Category",
    size="Sales",
    hover_data=["Sub-Category", "Region"],
    title="Relationship Between Discount and Profit"
)

fig5.update_layout(template="plotly_dark")

st.plotly_chart(fig5, use_container_width=True)

# --------------------------------
# DATA TABLE
# --------------------------------

st.subheader("📄 Detailed Sales Data")

st.dataframe(
    filtered_df,
    use_container_width=True
)

# --------------------------------
# DOWNLOAD DATA
# --------------------------------

csv = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="⬇️ Download Filtered Data",
    data=csv,
    file_name="filtered_sales_data.csv",
    mime="text/csv"
)

# --------------------------------
# FOOTER
# --------------------------------

st.markdown("---")

st.success("Dashboard loaded successfully!")

st.caption(
    "Sales Analytics Dashboard | Developed using Python, "
    "Pandas, Streamlit and Plotly"
)
