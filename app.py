import streamlit as st
import db
import pandas as pd
db.init_db()
st.title("Personal Budget Tracker")

rows=db.get_transaction()
df=pd.DataFrame(rows,columns=["id","date","type","category","amount","note"])

st.dataframe(df,hide_index=True)

with st.sidebar:

    st.header("Add Transaction")
    type_=st.radio("Type",["Income", "Expense"])
    
    if type_=="Income":
        category=st.selectbox("categories",["Salary","Bank Interest","Dividends","Investment Returns","Other"])
    else :
        category=st.selectbox("categories",["Food","Rent","Electricity","Water","Transport","Shopping","Healthcare","Entertainment","Education","Personal Care","Other"])
    
    amount=st.number_input("Enter Amount:",min_value=0.0,step=10.0)    

    date=st.date_input("Enter date:")

    note=st.text_input("Note:")

    if st.button("Add"):
        if amount>0:
            db.add_transaction(str(date),type_,category,amount,note)
            st.write("Transaction added")
            st.rerun()
        else: st.error("Amount must be greater that 0")

    income = df[df["type"] == "Income"]["amount"].sum()
    expense = df[df["type"]=="Expense"]["amount"].sum()

    balance=income-expense

    income_col, expense_col, balance_col=st.columns(3)

    income_col.metric("Income",income)
    expense_col.metric("Expense",expense)
    balance_col.metric("Balance",balance)

    del_id=st.number_input("Delete by ID",min_value=0,step=1)
    
    if st.button("Delete"):
        db.delete_transaction(int(del_id))
        st.rerun()