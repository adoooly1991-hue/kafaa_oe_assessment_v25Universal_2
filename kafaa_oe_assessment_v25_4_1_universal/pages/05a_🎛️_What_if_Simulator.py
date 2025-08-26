
import streamlit as st
st.title("05a — What‑if Simulator")
avail = st.session_state.get("avail_sec",28800.0); demand = st.session_state.get("demand_units",100.0)
ct_table = st.session_state.get("ct_table", [])
bneck = max([r.get("ct",0) for r in ct_table], default=0.0)
st.metric("Bottleneck CT (s)", f"{bneck:,.0f}"); st.metric("Capacity (u/shift)", f"{(avail/max(bneck,1)):,.1f}")
chg = st.slider("Reduce bottleneck CT by (%)", 0, 50, 10)
new_b = bneck*(1-chg/100.0); st.metric("New Capacity (u/shift)", f"{(avail/max(new_b,1)):,.1f}")
