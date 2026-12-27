import streamlit as st
import db
import pandas as pd
import plotly.express as px

db.init_db()
st.title("Personal Budget Tracker")

rows = db.get_transaction()
df = pd.DataFrame(rows, columns=["id", "date", "type", "category", "amount", "note"])

st.dataframe(df, hide_index=True)

with st.sidebar:

    st.header("Add Transaction")
    type_ = st.radio("Type", ["Income", "Expense"])

    if type_ == "Income":
        category = st.selectbox("Category", ["Salary", "Bank Interest", "Dividends", "Investment Returns", "Other"])
    else:
        category = st.selectbox("Category", ["Food", "Rent", "Electricity", "Water", "Transport", "Shopping", "Healthcare", "Entertainment", "Education", "Personal Care", "Other"])

    amount = st.number_input("Enter Amount:", min_value=0.0, step=10.0)

    tdate = st.date_input("Enter date:")        # CHANGED: renamed from date (date is a Python word)

    note = st.text_input("Note:")

    if st.button("Add"):
        if amount > 0:
            db.add_transaction(str(tdate), type_, category, amount, note)
            st.rerun()
        else:
            st.error("Amount must be greater than 0")

    income = df[df["type"] == "Income"]["amount"].sum()
    expense = df[df["type"] == "Expense"]["amount"].sum()

    balance = income - expense

    income_col, expense_col, balance_col = st.columns(3)

    income_col.metric("Income", f"₹{income:.0f}")        # CHANGED: rupee sign, no decimals
    expense_col.metric("Expense", f"₹{expense:.0f}")     # CHANGED
    balance_col.metric("Balance", f"₹{balance:.0f}")     # CHANGED

    del_id = st.number_input("Delete by ID", min_value=0, step=1)

    if st.button("Delete"):
        db.delete_transaction(int(del_id))
        st.rerun()


st.header("Expense Chart")
expense_df = df[df["type"] == "Expense"]
if not expense_df.empty:
    figure_ex = px.pie(expense_df, names="category", values="amount")
    st.plotly_chart(figure_ex)
else:                                                    # CHANGED: friendly message
    st.info("No expenses yet")


st.header("Income Chart")
income_df = df[df["type"] == "Income"]
if not income_df.empty:
    figure_in = px.pie(income_df, names="category", values="amount")
    st.plotly_chart(figure_in)
else:                                                    # CHANGED
    st.info("No income yet")


if not df.empty:                                         # CHANGED: guard for the bar chart
    df["month"] = df["date"].str[:7]

    monthly_data = df.groupby(["month", "type"])["amount"].sum().reset_index()

    st.header("Monthly Summary")
    fig_month = px.bar(monthly_data, x="month", y="amount", color="type", barmode="group")
    fig_month.update_yaxes(tickformat=".0f")
    fig_month.update_xaxes(type="category")
    st.plotly_chart(fig_month)