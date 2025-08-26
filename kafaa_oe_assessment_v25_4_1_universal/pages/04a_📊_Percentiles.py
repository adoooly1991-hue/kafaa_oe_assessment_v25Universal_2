
import streamlit as st, numpy as np, yaml, pandas as pd, plotly.graph_objects as go, os
st.title("04a — Percentiles & Benchmarks")
templates = yaml.safe_load(open("templates.yaml","r",encoding="utf-8"))
bm = templates.get("profiles",{}).get(st.session_state.get("profile_key"),{}).get("benchmarks",{})
dio_t = bm.get("inventory_days", 45); ccc_t = bm.get("ccc_benchmark_days", 60)
takt = st.session_state.get("takt_sec"); ct_table = st.session_state.get("ct_table", [])
ct_max = max([r.get("ct",0) for r in ct_table], default=0); ct_over_takt = (ct_max / max(takt,1)) if takt else 1.0
dio = st.number_input("DIO (days)", value=float(dio_t), step=1.0)
ccc = st.number_input("CCC (days)", value=float(ccc_t), step=1.0)
fpy = st.number_input("FPY (%)", value=95.0, step=0.5)
def pct(value): ref = np.array([value*0.6, value*0.8, value, value*1.2, value*1.4], dtype=float); return round(100*(ref<value).mean(),1)
cards = pd.DataFrame({"Metric":["FPY","CT/Takt (lower=better)","DIO (lower=better)","CCC (lower=better)"],"Percentile":[pct(fpy),pct(1.0/(ct_over_takt or 1)),pct(1.0/dio),pct(1.0/ccc)]})
st.dataframe(cards, hide_index=True, use_container_width=True)
fig = go.Figure(go.Bar(x=cards["Metric"], y=cards["Percentile"], text=[f"{p:.1f}%" for p in cards["Percentile"]], textposition="outside"))
fig.update_yaxes(range=[0,100]); fig.update_layout(title="Percentile Position", height=380); st.plotly_chart(fig, use_container_width=True)
os.makedirs("_charts", exist_ok=True)
try: fig.write_image("_charts/percentiles.png"); st.session_state.setdefault("kpi_imgs", {})["percentiles"] = "_charts/percentiles.png"
except Exception as e: st.warning(f"Could not save image: {e}")
