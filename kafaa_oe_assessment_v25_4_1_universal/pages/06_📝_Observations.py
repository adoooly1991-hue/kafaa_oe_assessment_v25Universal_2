
import streamlit as st
st.title("06 — Observations (PQCDSM)")
factory = st.text_input("Factory Name", "Your Factory"); year = st.number_input("Year", value=2025, step=1)
avail = st.session_state.get("avail_sec", 28800.0); demand = st.session_state.get("demand_units", 100.0); takt = avail / max(demand,1.0)
ct_table = st.session_state.get("ct_table", []); cts = [r.get("ct") for r in ct_table if r.get("ct") is not None]
bneck = max(cts) if cts else None; over_handling_cost = st.number_input("Over-handling annual cost (SAR)", value=0.0, step=10000.0); lost_sales = st.number_input("Lost sales (SAR)", value=0.0, step=10000.0)
confidence = "Measured" if cts else "Inferred"
paragraph = (f"Material Flow was observed within {factory}. Available time per shift is {avail:,.0f} s at a demand of {demand:,.0f} units, giving takt {takt:,.0f} s/unit. " + (f"The bottleneck CT is ~{bneck:,.0f} s (capacity ≈ {avail/max(bneck,1):,.1f} units/shift). " if bneck else "") + f"Observed rehandling, queues, and transfers are estimated at {over_handling_cost:,.0f} SAR/year. Lost sales or unused capacity are ~{lost_sales:,.0f} SAR in {year}. [Confidence: {confidence}].")
st.text_area("Narrative", value=paragraph, height=260, key="obs_text"); st.session_state["observations"] = [st.session_state["obs_text"]]

st.subheader("Photo Evidence")
photos = st.file_uploader("Upload photos (JPG/PNG)", type=["jpg","jpeg","png"], accept_multiple_files=True)
paths = []
import os
if photos:
    os.makedirs("_evidence", exist_ok=True)
    for f in photos:
        p = f"_evidence/{f.name}"; open(p,"wb").write(f.read()); paths.append(p)
st.session_state["evidence_paths"] = paths
