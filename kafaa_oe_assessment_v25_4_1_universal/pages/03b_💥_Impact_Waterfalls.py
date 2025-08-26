
import streamlit as st, pandas as pd, plotly.graph_objects as go, os
st.title("03b — Impact Waterfalls")
st.caption("Three visuals: Identified Savings, Frozen Cash (inventory), Sales Opportunity.")

sv_df = st.session_state.get("savings_df") or pd.DataFrame([
    {"category":"Labor productivity","value":150000},
    {"category":"Material handling","value":80000},
    {"category":"Scrap/defects reduction","value":120000},
    {"category":"Energy/utilities optimization","value":60000},
])
sv_edit = st.data_editor(sv_df, num_rows="dynamic", use_container_width=True, column_config={"value": st.column_config.NumberColumn("Value (SAR/yr)", step=10000)})
st.session_state["savings_df"] = sv_edit
total_sav = float(sv_edit["value"].sum()) if not sv_edit.empty else 0.0
st.session_state.setdefault("savings", {})["total"] = total_sav
labels = ["Start"] + sv_edit["category"].astype(str).tolist() + ["Total"]
measures = ["relative"] + ["relative"]*len(sv_edit) + ["total"]
y = [0.0] + sv_edit["value"].tolist() + [total_sav]
fig_sav = go.Figure(go.Waterfall(x=labels, measure=measures, y=y)); fig_sav.update_layout(title="Identified Savings — Waterfall", height=310)

age_cut = st.number_input("Frozen threshold (days)", value=90, step=5)
inv_df = st.session_state.get("inv_age_df") or pd.DataFrame([
    {"age_bucket":"0-30","value":300000},
    {"age_bucket":"31-60","value":200000},
    {"age_bucket":"61-90","value":150000},
    {"age_bucket":">90","value":250000},
])
inv_edit = st.data_editor(inv_df, num_rows="dynamic", use_container_width=True, column_config={"value": st.column_config.NumberColumn("Value (SAR)", step=50000)})
st.session_state["inv_age_df"] = inv_edit
def lower(b):
    try:
        if b.startswith(">"): return int(b[1:])
        return int(b.split("-")[0])
    except: return 9999
frozen = inv_edit[inv_edit["age_bucket"].astype(str).apply(lower) >= age_cut]["value"].sum() if not inv_edit.empty else 0.0
fig_cash = go.Figure(go.Waterfall(x=["Start","Frozen","Total"], measure=["relative","relative","total"], y=[0.0, frozen, frozen])); fig_cash.update_layout(title="Frozen Cash — Waterfall", height=310)

avail = st.session_state.get("avail_sec", 28800.0); demand = st.session_state.get("demand_units", 100.0)
ct_table = st.session_state.get("ct_table", []); cts = [r.get("ct",0) for r in ct_table]; bneck = max(cts) if cts else 0.0
capacity = avail / max(bneck,1.0) if bneck else 0.0
mode = st.radio("Mode", ["Demand-constrained (lost sales)","Capacity-constrained (unused capacity)"], index=0, horizontal=True)
margin = st.number_input("Margin per unit (SAR)", value=float(st.session_state.get("champion_margin_per_unit", 50.0)), step=10.0)
opp_units = max(0.0, demand - capacity) if mode.startswith("Demand") else max(0.0, capacity - demand)
sales_opp = opp_units * margin
fig_opp = go.Figure(go.Waterfall(x=["Start","Opportunity","Total"], measure=["relative","relative","total"], y=[0.0, sales_opp, sales_opp])); fig_opp.update_layout(title="Sales Opportunity — Waterfall", height=310)

c1,c2,c3 = st.columns(3)
with c1: st.plotly_chart(fig_sav, use_container_width=True)
with c2: st.plotly_chart(fig_cash, use_container_width=True)
with c3: st.plotly_chart(fig_opp, use_container_width=True)

os.makedirs("_charts", exist_ok=True)
try:
    fig_sav.write_image("_charts/wf_savings.png")
    fig_cash.write_image("_charts/wf_frozen_cash.png")
    fig_opp.write_image("_charts/wf_sales_opp.png")
    wf = st.session_state.get("wf_imgs", {}); wf["savings"] = "_charts/wf_savings.png"; wf["frozen_cash"] = "_charts/wf_frozen_cash.png"; wf["sales_opp"] = "_charts/wf_sales_opp.png"
    st.session_state["wf_imgs"] = wf
    st.success("Saved all waterfall charts for export.")
except Exception as e:
    st.warning(f"Could not save waterfall images: {e}")
