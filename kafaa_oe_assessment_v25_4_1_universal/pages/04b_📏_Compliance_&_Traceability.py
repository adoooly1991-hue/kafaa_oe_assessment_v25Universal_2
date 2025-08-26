
import streamlit as st, yaml, pandas as pd
st.title("04b — Compliance & Traceability")
st.caption("Capture sector-specific certifications and traceability KPIs. Fields enable richer observations & exports.")

bm = yaml.safe_load(open("templates.yaml","r",encoding="utf-8")).get("profiles",{}).get(st.session_state.get("profile_key"),{}).get("benchmarks",{})
profile = st.session_state.get("profile_key")

col1,col2 = st.columns(2)
with col1:
    cert = st.text_input("Primary certification (e.g., ISO9001, AS9100, IATF16949, HACCP)", value="ISO9001")
    supplier_otd = st.number_input("Supplier OTD (%)", value=85.0, step=1.0)
    trace_min = st.number_input("Traceability retrieval time (min)", value=30.0, step=5.0)
with col2:
    calibration = st.number_input("Calibration on-time (%)", value=95.0, step=1.0)
    training = st.number_input("Mandatory training completion (%)", value=90.0, step=1.0)
    audit_nc = st.number_input("Open audit nonconformities", value=2, step=1)

# Defense-only extras (show but optional)
with st.expander("Defense extras (optional)"):
    as9100 = st.selectbox("AS9100 status", ["N/A","Not certified","In progress","Certified"], index=0)
    itar = st.selectbox("ITAR/EAR controls", ["N/A","No","Partial","Yes"], index=0)
    fai = st.number_input("AS9102 FAI First-Pass (%)", value=0.0, step=0.5)
    fod = st.number_input("FOD incidents per 1k hours", value=0.0, step=0.1)

df = pd.DataFrame([{
    "Certification": cert, "Supplier OTD %": supplier_otd, "Traceability (min)": trace_min,
    "Calibration on-time %": calibration, "Training %": training, "Open audit NC": audit_nc,
    "AS9100": as9100 if 'as9100' in locals() else "N/A",
    "ITAR/EAR": itar if 'itar' in locals() else "N/A",
    "FAI %": fai if 'fai' in locals() else "N/A",
    "FOD/k hrs": fod if 'fod' in locals() else "N/A",
}])
st.dataframe(df, hide_index=True, use_container_width=True)
st.session_state["compliance_summary"] = df.to_dict("records")[0]
