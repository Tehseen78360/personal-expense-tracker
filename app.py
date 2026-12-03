import streamlit as st
import pandas as pd
from datetime import date

st.set_page_config(
    page_title="Personal Expense Tracker",
    page_icon="💰",
    layout="wide"
)

st.title("💰 Personal Expense Tracker")
st.caption("A simple dashboard to record, explore, and manage everyday spending.")

CATEGORIES = ["Food", "Transport", "Shopping", "Bills", "Education", "Health", "Entertainment", "Other"]

# Keep transactions available while the app session is open.
if "transactions" not in st.session_state:
    st.session_state.transactions = pd.DataFrame([
        {"Date": date(2026, 12, 1), "Description": "Groceries", "Category": "Food", "Type": "Expense", "Amount": 4200.0},
        {"Date": date(2026, 12, 2), "Description": "Bus fare", "Category": "Transport", "Type": "Expense", "Amount": 350.0},
        {"Date": date(2026, 12, 2), "Description": "Monthly allowance", "Category": "Other", "Type": "Income", "Amount": 25000.0},
        {"Date": date(2026, 12, 3), "Description": "Notebook and pens", "Category": "Education", "Type": "Expense", "Amount": 850.0},
        {"Date": date(2026, 12, 3), "Description": "Mobile package", "Category": "Bills", "Type": "Expense", "Amount": 1200.0},
    ])

with st.sidebar:
    st.header("➕ Add a transaction")
    with st.form("transaction_form", clear_on_submit=True):
        transaction_date = st.date_input("Date", value=date.today())
        description = st.text_input("Description", placeholder="e.g. Lunch")
        category = st.selectbox("Category", CATEGORIES)
        transaction_type = st.selectbox("Type", ["Expense", "Income"])
        amount = st.number_input("Amount (PKR)", min_value=1.0, value=500.0, step=100.0)
        submitted = st.form_submit_button("Add transaction", use_container_width=True)

        if submitted:
            if not description.strip():
                st.error("Please enter a description.")
            else:
                new_row = pd.DataFrame([{
                    "Date": transaction_date,
                    "Description": description.strip(),
                    "Category": category,
                    "Type": transaction_type,
                    "Amount": float(amount)
                }])
                st.session_state.transactions = pd.concat(
                    [st.session_state.transactions, new_row], ignore_index=True
                )
                st.success("Transaction added!")

    st.divider()
    st.info("Tip: Add your own income and expenses. Your entries remain available during this app session.")

df = st.session_state.transactions.copy()
df["Date"] = pd.to_datetime(df["Date"]).dt.date

income = df.loc[df["Type"] == "Income", "Amount"].sum()
expenses = df.loc[df["Type"] == "Expense", "Amount"].sum()
balance = income - expenses

col1, col2, col3 = st.columns(3)
col1.metric("Total income", f"PKR {income:,.0f}")
col2.metric("Total expenses", f"PKR {expenses:,.0f}")
col3.metric("Remaining balance", f"PKR {balance:,.0f}", delta=f"PKR {balance:,.0f}")

st.divider()

left, right = st.columns(2)

with left:
    st.subheader("📊 Expenses by category")
    expense_df = df[df["Type"] == "Expense"]
    if not expense_df.empty:
        category_totals = expense_df.groupby("Category")["Amount"].sum().sort_values(ascending=False)
        st.bar_chart(category_totals)
    else:
        st.info("Add an expense to see the category chart.")

with right:
    st.subheader("📅 Daily spending")
    if not expense_df.empty:
        daily_totals = expense_df.groupby("Date")["Amount"].sum().sort_index()
        daily_totals.index = daily_totals.index.astype(str)
        st.line_chart(daily_totals)
    else:
        st.info("Add an expense to see the daily spending chart.")

st.divider()
st.subheader("🔎 Transaction history")

filter_type = st.selectbox("Filter by transaction type", ["All", "Expense", "Income"])
shown_df = df if filter_type == "All" else df[df["Type"] == filter_type]
shown_df = shown_df.sort_values("Date", ascending=False)

display_df = shown_df.copy()
display_df["Date"] = display_df["Date"].astype(str)
st.dataframe(display_df, use_container_width=True, hide_index=True)

csv_data = df.to_csv(index=False).encode("utf-8")
st.download_button(
    "⬇️ Download transaction history (CSV)",
    data=csv_data,
    file_name="expense_transactions.csv",
    mime="text/csv"
)

st.caption("Demo project built with Streamlit and pandas. Currency is shown in Pakistani rupees (PKR).")
