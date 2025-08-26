
import streamlit as st, pandas as pd
st.title("07 — Countermeasures (PACE)")
df = st.session_state.get("actions_df") or pd.DataFrame([
    {"stage":"Assembly","waste":"defects","action":"Operator certification & error-proofing","est_annual_benefit":250000,"owner":"QA","due":"2025‑10‑15"},
    {"stage":"Logistics","waste":"waiting","action":"Heijunka pitch + supermarket pull","est_annual_benefit":180000,"owner":"Prod","due":"2025‑11‑01"},
])
pain = st.slider("Pain", 1, 5, 4); align = st.slider("Alignment", 1, 5, 4); conf = st.slider("Confidence", 1, 5, 3); effort = st.slider("Effort (lower better)", 1, 5, 3)
def priority(p,a,c,e):
    score = p*a*c / max(e,1)
    if score >= 12: return "Now", score
    if score >= 8: return "Next", score
    return "Later", score
df["PACE_priority"], df["PACE_score"] = zip(*[priority(pain,align,conf,effort) for _ in range(len(df))])
edit = st.data_editor(df, num_rows="dynamic", use_container_width=True, column_config={"est_annual_benefit": st.column_config.NumberColumn("Est. Annual Benefit (SAR)", step=10000),"PACE_priority": st.column_config.Column("Priority", disabled=True),"PACE_score": st.column_config.NumberColumn("PACE Score", disabled=True)})
st.session_state["actions_df"] = edit
