
import streamlit as st, plotly.graph_objects as go, os
st.title("03a — Executive Dashboard (CT vs Takt)")
takt = st.session_state.get("takt_sec"); ct_table = st.session_state.get("ct_table", [])
steps = [r.get("step") for r in ct_table]; cts = [r.get("ct") for r in ct_table]
ct_max = max(cts) if cts else None
c1,c2,c3,c4 = st.columns(4)
with c1: st.metric("Takt (s)", f"{takt:,.0f}" if takt else "-")
with c2: st.metric("Bottleneck CT (s)", f"{ct_max:,.0f}" if ct_max else "-")
with c3: st.metric("Savings (SAR/yr)", f"{st.session_state.get('savings',{}).get('total',0):,.0f}")
with c4: st.metric("Inventory (SAR)", f"{st.session_state.get('financials_inventory',0):,.0f}")
if steps and takt:
    fig = go.Figure(); fig.add_bar(x=steps, y=cts, name="CT (s)"); fig.add_scatter(x=steps, y=[takt]*len(steps), mode="lines", name="Takt")
    fig.update_layout(height=360, title="Cycle Time vs Takt", legend=dict(orientation="h"))
    st.plotly_chart(fig, use_container_width=True)
    os.makedirs("_charts", exist_ok=True)
    try: fig.write_image("_charts/ct_vs_takt.png"); st.session_state.setdefault("kpi_imgs", {})["ct_vs_takt"] = "_charts/ct_vs_takt.png"
    except Exception as e: st.warning(f"Could not save image: {e}")
else: st.info("Enter steps & CTs in **05 — VSM Diagram**.")
