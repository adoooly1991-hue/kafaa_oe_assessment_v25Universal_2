
import streamlit as st, pandas as pd, os
from core.report import export_pptx, export_pdf
st.title("08 — Export")
brand_primary = "#C00000"; logo_path = "assets/kafaa_logo.png" if os.path.exists("assets/kafaa_logo.png") else None
obs = st.session_state.get("observations", []); kpi_imgs = st.session_state.get("kpi_imgs", {}); wc_imgs = st.session_state.get("wc_imgs", {}); wf_imgs = st.session_state.get("wf_imgs", {})
compliance = st.session_state.get("compliance_summary")
actions_df = st.session_state.get("actions_df", pd.DataFrame()); steps = [r.get("step") for r in st.session_state.get("ct_table", [])]
push_pull = st.session_state.get("push_pull"); stores_flags = st.session_state.get("stores_flags"); evidence = st.session_state.get("evidence_paths", []); review_notes = st.session_state.get("review_notes", [])
col1,col2 = st.columns(2)
with col1:
    pptx_name = "Kafaa_OE_Assessment_v25_4_universal.pptx"
    if st.button("Export PPTX"):
        export_pptx(pptx_name, observations=obs, actions_df=actions_df, kpi_imgs=kpi_imgs, wc_imgs=wc_imgs, wf_imgs=wf_imgs, ct_table=st.session_state.get("ct_table"), takt_sec=st.session_state.get("takt_sec"), steps=steps, push_pull=push_pull, stores_flags=stores_flags, evidence=evidence, review_notes=review_notes, brand_primary=brand_primary, logo_path=logo_path, compliance=compliance)
        with open(pptx_name, "rb") as f: st.download_button("Download PPTX", data=f.read(), file_name=pptx_name, mime="application/vnd.openxmlformats-officedocument.presentationml.presentation")
with col2:
    pdf_name = "Kafaa_OE_Assessment_v25_4_universal.pdf"
    if st.button("Export PDF"):
        export_pdf(pdf_name, paragraphs=obs, kpi_imgs=kpi_imgs, wc_imgs=wc_imgs, wf_imgs=wf_imgs, logo_path=logo_path)
        with open(pdf_name, "rb") as f: st.download_button("Download PDF", data=f.read(), file_name=pdf_name, mime="application/pdf")
