import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

st.set_page_config(
    page_title="Retail Pulse",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Retail Pulse")
st.subheader("Business Intelligence and Sales Forecasting")
st.write("Analyze retail sales and predict future revenue.")

# Generate sample sales data
@st.cache_data
def create_data():
    np.random.seed(42)

    dates = pd.date_range(
        start="2024-01-01",
        periods=24,
        freq="MS"
    )

    categories = ["Clothing", "Electronics", "Groceries"]
    regions = ["South", "North", "East", "West"]

    data = []

    for date in dates:
        for category in categories:
            for region in regions:
                sales = np.random.randint(5000, 20000)

                data.append({
                    "Date": date,
                    "Category": category,
                    "Region": region,
                    "Sales": sales
                })

    return pd.DataFrame(data)

df = create_data()

# Sidebar filters
st.sidebar.header("Dashboard Filters")

category = st.sidebar.selectbox(
    "Select Category",
    ["All"] + list(df["Category"].unique())
)

region = st.sidebar.selectbox(
    "Select Region",
    ["All"] + list(df["Region"].unique())
)

filtered = df.copy()

if category != "All":
    filtered = filtered[filtered["Category"] == category]

if region != "All":
    filtered = filtered[filtered["Region"] == region]

# KPI metrics
total_sales = filtered["Sales"].sum()
average_sales = filtered["Sales"].mean()
total_records = len(filtered)

c1, c2, c3 = st.columns(3)

c1.metric("Total Revenue", f"₹{total_sales:,.0f}")
c2.metric("Average Sales", f"₹{average_sales:,.0f}")
c3.metric("Total Records", total_records)

st.divider()

# Monthly revenue
st.subheader("📈 Monthly Revenue Trend")

monthly = (
    filtered.groupby("Date")["Sales"]
    .sum()
    .reset_index()
)

fig1 = px.line(
    monthly,
    x="Date",
    y="Sales",
    markers=True,
    title="Monthly Sales Performance"
)

st.plotly_chart(fig1, use_container_width=True)

# Category analysis
st.subheader("📦 Revenue by Category")

category_sales = (
    filtered.groupby("Category")["Sales"]
    .sum()
    .reset_index()
)

fig2 = px.bar(
    category_sales,
    x="Category",
    y="Sales",
    color="Category"
)

st.plotly_chart(fig2, use_container_width=True)

# Region analysis
st.subheader("🌍 Revenue by Region")

region_sales = (
    filtered.groupby("Region")["Sales"]
    .sum()
    .reset_index()
)

fig3 = px.pie(
    region_sales,
    names="Region",
    values="Sales",
    hole=0.4
)

st.plotly_chart(fig3, use_container_width=True)

# Sales Forecasting
st.subheader("🔮 Future Sales Forecast")

if len(monthly) >= 2:
    x = np.arange(len(monthly))
    y = monthly["Sales"].values

    model = np.polyfit(x, y, 1)

    future_x = np.arange(len(monthly), len(monthly) + 3)
    predictions = np.polyval(model, future_x)
    predictions = np.maximum(predictions, 0)

    future_dates = pd.date_range(
        start=monthly["Date"].iloc[-1] + pd.DateOffset(months=1),
        periods=3,
        freq="MS"
    )

    forecast = pd.DataFrame({
        "Date": future_dates,
        "Predicted Sales": predictions
    })

    fig4 = px.line(
        forecast,
        x="Date",
        y="Predicted Sales",
        markers=True,
        title="Next 3 Months Sales Forecast"
    )

    st.plotly_chart(fig4, use_container_width=True)

    st.dataframe(forecast, use_container_width=True)

# Recent records
st.subheader("📋 Recent Sales Records")

st.dataframe(
    filtered.sort_values("Date", ascending=False).head(10),
    use_container_width=True
)

st.success("Retail Pulse Dashboard Loaded Successfully!")
