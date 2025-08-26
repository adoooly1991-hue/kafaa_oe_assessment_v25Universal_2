
import streamlit as st, plotly.graph_objects as go, os
st.title("11 — Cash‑to‑Cash (CCC)")
dso = st.number_input("DSO (days)", value=45.0, step=1.0)
dio = st.number_input("DIO (days)", value=45.0, step=1.0)
dpo = st.number_input("DPO (days)", value=45.0, step=1.0)
ccc = dso + dio - dpo
st.metric("CCC (days)", f"{ccc:,.1f}")
fig = go.Figure(go.Bar(x=["DSO","DIO","DPO","CCC"], y=[dso,dio,-dpo,ccc])); fig.update_layout(title="Cash Cycle Components", height=360)
st.plotly_chart(fig, use_container_width=True)
os.makedirs("_charts", exist_ok=True)
try: fig.write_image("_charts/ccc_trend.png"); wc = st.session_state.get("wc_imgs", {}); wc["ccc_trend"] = "_charts/ccc_trend.png"; st.session_state["wc_imgs"] = wc
except Exception as e: st.warning(f"Could not save CCC image: {e}")
