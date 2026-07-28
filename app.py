import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Restaurant Sales Analytics Dashboard",
    page_icon="🍽️",
    layout="wide"
)

st.title("🍽️ Restaurant Sales Analytics Dashboard")

# Read CSV file
df = pd.read_csv("data/restaurant_sales.csv")

# Create Total column if it doesn't exist
if "Total" not in df.columns:
    df["Total"] = df["Quantity"] * df["Price"]

# KPI Cards
col1, col2, col3, col4 = st.columns(4)

col1.metric("💰 Total Revenue", f"₹{df['Total'].sum():,.0f}")
col2.metric("🛒 Total Orders", len(df))
col3.metric("🍕 Food Items", df["Food_Item"].nunique())
col4.metric("💳 Payment Methods", df["Payment_Method"].nunique())

st.subheader("📋 Dataset")
st.dataframe(df)

st.subheader("💳 Payment Method")
st.bar_chart(df["Payment_Method"].value_counts())

st.subheader("🍔 Best Selling Food")
st.bar_chart(df["Food_Item"].value_counts())

st.subheader("📂 Category Revenue")
category = df.groupby("Category")["Total"].sum()
st.bar_chart(category)

st.subheader("📅 Daily Revenue")
daily = df.groupby("Date")["Total"].sum()
st.line_chart(daily)

st.subheader("⏰ Peak Hours")
hours = pd.to_datetime(df["Time"]).dt.hour
st.line_chart(hours.value_counts().sort_index())
# ==========================
# Sidebar Filters
# ==========================
st.sidebar.title("🔍 Filters")
category = st.sidebar.selectbox(
    "Select Category",
    ["All"] + list(df["Category"].unique())
)
payment = st.sidebar.selectbox(
    "Payment Method",
    ["All"] + list(df["Payment_Method"].unique())
)
date = st.sidebar.selectbox(
    "Select Date",
    ["All"] + list(df["Date"].unique())
)
filtered_df = df.copy()
if category != "All":
    filtered_df = filtered_df[
        filtered_df["Category"] == category
    ]
if payment != "All":
    filtered_df = filtered_df[
        filtered_df["Payment_Method"] == payment
    ]
if date != "All":
    filtered_df = filtered_df[
        filtered_df["Date"] == date
    ]
    # ==========================
# Download Filtered Data
# ==========================

csv = filtered_df.to_csv(index=False).encode("utf-8")

st.sidebar.download_button(
    label="📥 Download Filtered CSV",
    data=csv,
    file_name="restaurant_sales_filtered.csv",
    mime="text/csv"
)
import plotly.express as px

# ==========================
# Payment Method Distribution
# ==========================

payment_data = (
    filtered_df["Payment_Method"]
    .value_counts()
    .reset_index()
)

payment_data.columns = ["Payment Method", "Count"]

fig = px.pie(
    payment_data,
    names="Payment Method",
    values="Count",
    title="💳 Payment Method Distribution",
    hole=0.4
)

fig.update_traces(
    textposition="inside",
    textinfo="percent+label"
)

fig.update_layout(
    legend_title="Payment Method"
)

st.plotly_chart(fig, use_container_width=True)
import streamlit as st

st.set_page_config(
    page_title="Restaurant Sales Analytics Dashboard",
    page_icon="🍽️",
    layout="wide",
    initial_sidebar_state="expanded"
)
st.markdown("""
<style>

/* Main background */
.stApp {
    background-color: #F8F9FA;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #1E3A5F;
}
/* Sidebar labels only */
section[data-testid="stSidebar"] label,
section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3,
section[data-testid="stSidebar"] p {
    color: white;
}

/* Selectbox text */
section[data-testid="stSidebar"] [data-baseweb="select"] {
    color: black !important;
}

section[data-testid="stSidebar"] [data-baseweb="select"] * {
    color: black !important;
}
/* Dashboard title */
h1 {
    color: #1E3A5F;
    text-align: center;
}

/* KPI Cards */
div[data-testid="metric-container"] {
    background-color: white;
    border: 2px solid #1E3A5F;
    padding: 15px;
    border-radius: 12px;
    box-shadow: 2px 2px 10px rgba(0,0,0,0.1);
}

/* Data Table */
[data-testid="stDataFrame"] {
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)
st.title("🍽️ Restaurant Sales Analytics Dashboard")
st.markdown("### Analyze restaurant sales with interactive charts and filters")
st.divider()
st.markdown("---")
st.markdown(
    """
    <center>
        <h4>🍴 Restaurant Sales Analytics Dashboard</h4>
        <p>Created by <b>Rashi Dewangan</b></p>
    </center>
    """,
    unsafe_allow_html=True
)
