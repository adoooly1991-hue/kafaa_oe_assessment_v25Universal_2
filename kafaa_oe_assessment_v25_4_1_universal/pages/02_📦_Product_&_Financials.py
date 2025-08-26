
import streamlit as st, pandas as pd
st.title("02 — Product & Financials")
file = st.file_uploader("Product Matrix (CSV/XLSX)", type=["csv","xlsx"])
df=None
if file:
    df = pd.read_csv(file) if file.name.lower().endswith(".csv") else pd.read_excel(file)
    st.dataframe(df.head(), use_container_width=True)
    prod_col = st.selectbox("Product column", options=df.columns)
    prod = st.selectbox("Champion product", options=df[prod_col].astype(str).tolist())
    st.session_state["champion_product_name"] = prod
    for c in ["Profit per Unit","Gross-Margin / Unit  (SAR)","Total Margin / Unit","Margin per Unit (SAR)"]:
        if c in df.columns:
            st.session_state["champion_margin_per_unit"] = float(df.loc[df[prod_col].astype(str)==prod, c].iloc[0]); break

st.subheader("Financial assessment")
rev = st.number_input("Revenue (SAR)", value=float(st.session_state.get("financials_revenue",0.0)))
cogs = st.number_input("COGS (SAR)", value=float(st.session_state.get("financials_cogs",0.0)))
ga = st.number_input("G&A (SAR)", value=float(st.session_state.get("financials_g&a",0.0)))
dep = st.number_input("Depreciation (SAR)", value=float(st.session_state.get("financials_depreciation",0.0)))
finexp = st.number_input("Financial Expenses (SAR)", value=float(st.session_state.get("financials_financial_expenses",0.0)))
inv = st.number_input("Inventory (SAR)", value=float(st.session_state.get("financials_inventory",0.0)))
ca = st.number_input("Current Assets (SAR)", value=float(st.session_state.get("financials_current_assets",0.0)))
cl = st.number_input("Current Liabilities (SAR)", value=float(st.session_state.get("financials_current_liabilities",0.0)))
if ca and cl:
    cash_ratio = (ca - inv) / max(cl, 1.0); st.metric("Cash Ratio (ex-inventory)", f"{cash_ratio:,.2f}")
    st.session_state["cash_ratio"] = cash_ratio
profit = rev - cogs - ga - dep - finexp
if rev: st.metric("Operating Profit (SAR)", f"{profit:,.0f}")
