
import streamlit as st
st.title("12 — VSM Charter & Signatures")
with st.form("charter"):
    factory = st.text_input("Factory/Plant", "Your Factory"); product = st.text_input("Champion Product", st.session_state.get("champion_product_name",""))
    scope = st.text_area("Scope", "End-to-end value stream from inbound through shipping")
    target_sar = st.number_input("Cost Saving Target (SAR/yr)", value=float(st.session_state.get("savings",{}).get("total",0)))
    submitted = st.form_submit_button("Save Charter")
if submitted: st.success("Charter details stored. Use Export to generate report.")
