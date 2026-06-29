import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Banking Fraud Analytics Platform",
    page_icon="🏦",
    layout="wide"
)

# ------------------------
# Load Data
# ------------------------
df = pd.read_csv("data/banking_transactions.csv")

def assign_risk(row):
    if row["is_fraud"] == 1 or row["amount"] > 7500:
        return "High Risk"
    elif row["amount"] > 3000 or row["transaction_hour"] < 5:
        return "Medium Risk"
    else:
        return "Low Risk"

df["risk_level"] = df.apply(assign_risk, axis=1)

# ------------------------
# Sidebar
# ------------------------
st.sidebar.title("🏦 Fraud Analytics")

st.sidebar.info("""
Analyze banking transactions and identify suspicious activity.

Features:
- Fraud Detection
- KPI Dashboard
- Transaction Analytics
- Interactive Charts
- CSV Export
""")

# ------------------------
# Title
# ------------------------
st.title("🏦 Banking Fraud Detection Platform")

st.caption(
    "Real-time fraud detection dashboard providing transaction monitoring, risk analysis, and business intelligence for banking operations."
)

# ------------------------
# KPIs
# ------------------------
total_transactions = len(df)
total_fraud = df["is_fraud"].sum()
fraud_rate = (total_fraud / total_transactions) * 100
total_amount = df["amount"].sum()

c1, c2, c3, c4 = st.columns(4)

c1.metric("Transactions", f"{total_transactions:,}")
c2.metric("Detected Fraud Transactions", int(total_fraud))
c3.metric("Fraud Detection Rate", f"{fraud_rate:.2f}%")
c4.metric("Total Amount", f"${total_amount:,.0f}")

st.divider()

high_risk = len(df[df["risk_level"] == "High Risk"])
medium_risk = len(df[df["risk_level"] == "Medium Risk"])
low_risk = len(df[df["risk_level"] == "Low Risk"])

st.subheader("Risk Level Summary")

r1, r2, r3 = st.columns(3)

r1.metric("🔴 High Risk", high_risk)
r2.metric("🟡 Medium Risk", medium_risk)
r3.metric("🟢 Low Risk", low_risk)

st.divider()

# ------------------------
# Filters
# ------------------------
st.subheader("Transaction Filters")

transaction = st.selectbox(
    "Transaction Type",
    ["All"] + sorted(df["transaction_type"].unique().tolist())
)

location = st.selectbox(
    "Location",
    ["All"] + sorted(df["location"].unique().tolist())
)

filtered = df.copy()

if transaction != "All":
    filtered = filtered[
        filtered["transaction_type"] == transaction
    ]

if location != "All":
    filtered = filtered[
        filtered["location"] == location
    ]

# ------------------------
# Charts
# ------------------------
st.subheader("Fraud by Transaction Type")

fraud_chart = (
    filtered.groupby("transaction_type")["is_fraud"]
    .sum()
    .reset_index()
)

fig = px.bar(
    fraud_chart,
    x="transaction_type",
    y="is_fraud",
    color="is_fraud",
    title="Fraud Cases by Transaction Type"
)

st.plotly_chart(fig, use_container_width=True)

# ------------------------
# Fraud Distribution
# ------------------------
st.subheader("Fraud Distribution")

pie = px.pie(
    filtered,
    names="is_fraud",
    title="Fraud vs Legitimate Transactions"
)

st.plotly_chart(pie, use_container_width=True)


st.subheader("Risk Level Distribution")

risk_chart = (
    filtered["risk_level"]
    .value_counts()
    .reset_index()
)

risk_chart.columns = ["Risk Level", "Count"]

fig = px.bar(
    risk_chart,
    x="Risk Level",
    y="Count",
    color="Risk Level",
    title="Transactions by Risk Level"
)

st.plotly_chart(fig, use_container_width=True)
# ------------------------
# Highest Risk Transactions
# ------------------------
st.subheader("🚨 Highest Risk Transactions")

risk = filtered.sort_values(
    by="amount",
    ascending=False
)

high_risk_df = risk[risk["risk_level"] == "High Risk"]

st.dataframe(high_risk_df.head(15))

# ------------------------
# Download
# ------------------------
csv = filtered.to_csv(index=False).encode()

st.download_button(
    "⬇ Download Transactions",
    csv,
    "fraud_transactions.csv",
    "text/csv"
)

# ------------------------
# Raw Data
# ------------------------
with st.expander("📂 View Full Dataset"):
    st.dataframe(filtered)

st.subheader("📈 Executive Insight")

top_location = (
    high_risk_df["location"]
    .value_counts()
    .idxmax()
)

top_type = (
    high_risk_df["transaction_type"]
    .value_counts()
    .idxmax()
)

st.success(
    f"""
High-risk transactions are most common in **{top_location}**.

The transaction type with the highest fraud activity is **{top_type}**.

Recommendation: Review transactions above **$7,500** and monitor wire transfers more closely.
"""
)

st.markdown("---")

st.markdown("""
<div style='text-align:center;
color:#888;
font-size:15px;
padding:20px;'>

<b>Built by Kavya Basani</b><br>

Python • Streamlit • Pandas • Plotly • SQLite • Machine Learning

</div>
""", unsafe_allow_html=True)