import streamlit as st
import db
import pandas as pd
db.init_db()
st.title("Personal Budget Tracker")

rows=db.get_transaction()
df=pd.DataFrame(rows,columns=["id","date","type","category","amount","note"])

st.dataframe(df,hide_index=True)