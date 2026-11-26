
import streamlit as st
import pandas as pd
import sqlite3
import plotly.express as px
from utils.problem_detective import detect_business_problems
from utils.what_if_simulator import simulate_discount
from utils.impact_tracker import save_impact, load_impact_history
# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="InsightMart",
    page_icon="📊",
    layout="wide"
)

# --------------------------------
# LOAD DATA FROM SQLITE
# --------------------------------

@st.cache_data
def load_data():
    connection = sqlite3.connect("data/insightmart.db")

    df = pd.read_sql(
        "SELECT * FROM superstore",
        connection
    )

    connection.close()

    df["Order Date"] = pd.to_datetime(df["Order Date"])

    return df


df = load_data()

# --------------------------------
# DASHBOARD TITLE
# --------------------------------

st.title("📊 InsightMart")
st.subheader("Retail Business Intelligence Dashboard")

st.write(
    "Analyse sales, profit, products and regional performance."
)

st.divider()

# --------------------------------
# SIDEBAR FILTERS
# --------------------------------

st.sidebar.header("Dashboard Filters")

categories = st.sidebar.multiselect(
    "Select Category",
    options=sorted(df["Category"].unique()),
    default=sorted(df["Category"].unique())
)

regions = st.sidebar.multiselect(
    "Select Region",
    options=sorted(df["Region"].unique()),
    default=sorted(df["Region"].unique())
)

# Date range filter
min_date = df["Order Date"].min().date()
max_date = df["Order Date"].max().date()

selected_dates = st.sidebar.date_input(
    "Select Order Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

if len(selected_dates) == 2:

    start_date, end_date = selected_dates

    filtered_df = df[
        (df["Category"].isin(categories)) &
        (df["Region"].isin(regions)) &
        (df["Order Date"].dt.date >= start_date) &
        (df["Order Date"].dt.date <= end_date)
    ].copy()

else:
    filtered_df = df.iloc[0:0].copy()

# --------------------------------
# KPI METRICS
# --------------------------------

total_sales = filtered_df["Sales"].sum()
total_profit = filtered_df["Profit"].sum()
total_quantity = filtered_df["Quantity"].sum()
total_records = len(filtered_df)

if total_sales != 0:
    profit_margin = (total_profit / total_sales) * 100
else:
    profit_margin = 0

st.subheader("Business Performance")

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric(
    "Total Sales",
    f"${total_sales:,.2f}"
)

col2.metric(
    "Total Profit",
    f"${total_profit:,.2f}"
)

col3.metric(
    "Quantity Sold",
    f"{total_quantity:,}"
)

col4.metric(
    "Total Records",
    f"{total_records:,}"
)

col5.metric(
    "Profit Margin",
    f"{profit_margin:.2f}%"
)

st.divider()

# --------------------------------
# CATEGORY ANALYSIS
# --------------------------------

st.subheader("Category Performance")

category_data = (
    filtered_df.groupby("Category", as_index=False)
    .agg(
        Sales=("Sales", "sum"),
        Profit=("Profit", "sum")
    )
)

fig1 = px.bar(
    category_data,
    x="Category",
    y="Sales",
    color="Category",
    title="Sales by Category",
    text_auto=".2s"
)

st.plotly_chart(fig1, use_container_width=True)

# SALES VS PROFIT COMPARISON

st.subheader("Sales vs Profit Comparison")

fig4 = px.bar(
    category_data,
    x="Category",
    y=["Sales", "Profit"],
    barmode="group",
    title="Sales and Profit by Category"
)

st.plotly_chart(fig4, use_container_width=True)

# --------------------------------
# REGIONAL ANALYSIS
# --------------------------------

st.subheader("Regional Performance")

region_data = (
    filtered_df.groupby("Region", as_index=False)
    .agg(
        Sales=("Sales", "sum"),
        Profit=("Profit", "sum")
    )
)

fig2 = px.bar(
    region_data,
    x="Region",
    y="Profit",
    color="Region",
    title="Profit by Region",
        text_auto=".2s"
)

st.plotly_chart(fig2, use_container_width=True)

# --------------------------------
# MONTHLY SALES TREND
# --------------------------------

st.subheader("Monthly Sales Trend")

monthly_data = (
    filtered_df
    .assign(Month=filtered_df["Order Date"].dt.to_period("M").astype(str))
    .groupby("Month", as_index=False)
    .agg(Sales=("Sales", "sum"))
    .sort_values("Month")
)

fig3 = px.line(
    monthly_data,
    x="Month",
    y="Sales",
    markers=True,
    title="Monthly Sales Trend"
)

st.plotly_chart(fig3, use_container_width=True)

# --------------------------------
# BUSINESS PROBLEM DETECTIVE
# --------------------------------

st.divider()

st.header("🔍 Business Problem Detective")

st.write(
    "Automatically identifies potential business problems "
    "using the currently selected dataset."
)

problems = detect_business_problems(filtered_df)

for index, problem in problems.iterrows():

    with st.expander(problem["Problem"]):

        st.write("**Finding:**", problem["Finding"])

        st.write(
            "**Suggested Action:**",
            problem["Recommendation"]
        )
        

# --------------------------------
# WHAT-IF DISCOUNT SIMULATOR
# --------------------------------

st.divider()

st.header("What-If Discount Simulator")

st.write(
    "Test how changing discount levels may affect "
    "profit under a simplified assumption."
)

new_discount = st.slider(
    "Select New Discount (%)",
    min_value=0,
    max_value=80,
    value=20,
    step=5
)

# Convert percentage into decimal
discount_value = new_discount / 100

# Run simulation on currently filtered data
simulation = simulate_discount(
    filtered_df,
    discount_value
)

col1, col2, col3 = st.columns(3)

col1.metric(
    "Current Profit",
    f"${simulation['current_profit']:,.2f}"
)

col2.metric(
    "Simulated Profit",
    f"${simulation['simulated_profit']:,.2f}"
)

col3.metric(
    "Profit Difference",
    f"${simulation['profit_difference']:,.2f}",
    delta=f"${simulation['profit_difference']:,.2f}"
)

if simulation["profit_difference"] > 0:
    st.success("The simulation estimates an increase in profit.")

elif simulation["profit_difference"] < 0:
    st.warning("The simulation estimates a decrease in profit.")

else:
    st.info("No estimated change in profit.")

st.caption(
    "Simulation assumes unchanged sales and costs. "
    "It is a simplified scenario, not a forecast."
)

# --------------------------------
# DATA TABLE
# --------------------------------

st.subheader("Retail Dataset")

st.dataframe(
    filtered_df,
    use_container_width=True
)

st.caption("InsightMart | Retail Business Decision Support System")


st.divider()
st.header("📈 Decision Impact Tracker")

st.write(
    "Track business decisions and compare profit before "
    "and after taking action."
)

with st.form("impact_form"):

    problem = st.text_input(
        "Business Problem",
        placeholder="Example: Low Furniture Profit"
    )

    action = st.text_input(
        "Action Taken",
        placeholder="Example: Reviewed discount strategy"
    )

    before_profit = st.number_input(
        "Profit Before Action (₹)",
        value=0.0
    )

    after_profit = st.number_input(
        "Profit After Action (₹)",
        value=0.0
    )

    submitted = st.form_submit_button("Save Business Impact")

    if submitted:
        if not problem.strip() or not action.strip():
            st.warning("Please enter both problem and action.")
        else:
            impact = save_impact(
                problem,
                action,
                before_profit,
                after_profit
            )

            st.success("Business impact saved successfully!")
            st.metric("Profit Impact", f"₹{impact:,.2f}")

# Display saved history
st.subheader("Decision History")

history = load_impact_history()

if not history.empty:
    st.dataframe(history, use_container_width=True)

    total_impact = history["Profit Impact"].sum()
    st.metric("Total Recorded Profit Impact", f"₹{total_impact:,.2f}")
else:
    st.info("No business decisions recorded yet.")


