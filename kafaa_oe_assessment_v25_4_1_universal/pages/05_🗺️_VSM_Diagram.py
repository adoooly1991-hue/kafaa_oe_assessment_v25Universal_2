
import streamlit as st, pandas as pd
st.title("05 — VSM Diagram & CT Inputs")
df = st.session_state.get("ct_df") or pd.DataFrame([{"step":"Cutting","ct":60},{"step":"Assembly","ct":90},{"step":"Pack/Ship","ct":70}])
edit = st.data_editor(df, num_rows="dynamic", use_container_width=True)
st.session_state["ct_df"] = edit
st.session_state["ct_table"] = [{"step": r["step"], "ct": float(r["ct"])} for _,r in edit.iterrows() if str(r["step"]).strip()!=""]
st.session_state["takt_sec"] = st.session_state.get("avail_sec",28800)/max(st.session_state.get("demand_units",100),1)

st.subheader("Signals & Stores")
steps = [r.get("step") for r in st.session_state.get("ct_table", [])]
if steps:
    sig_df = st.session_state.get("signals_df") or pd.DataFrame([{"step": s, "signal":"Push","supermarket":False,"fifo":False,"pacemaker": False} for s in steps])
    sig_df = sig_df[sig_df["step"].isin(steps)]
    missing = [s for s in steps if s not in sig_df["step"].tolist()]
    if missing:
        sig_df = pd.concat([sig_df, pd.DataFrame([{"step": m, "signal":"Push","supermarket":False,"fifo":False,"pacemaker": False} for m in missing])], ignore_index=True)
    sig_edit = st.data_editor(sig_df, num_rows="dynamic", use_container_width=True, column_config={
        "signal": st.column_config.SelectboxColumn("Signal", options=["Push","Pull"], required=True),
        "supermarket": st.column_config.CheckboxColumn("Supermarket before?", default=False),
        "fifo": st.column_config.CheckboxColumn("FIFO lane?", default=False),
        "pacemaker": st.column_config.CheckboxColumn("Pacemaker?", default=False),
    })
    st.session_state["signals_df"] = sig_edit
    st.session_state["push_pull"] = { r["step"]: r["signal"] for _,r in sig_edit.iterrows() }
    st.session_state["stores_flags"] = { r["step"]: {"supermarket": bool(r["supermarket"]), "fifo": bool(r["fifo"]), "pacemaker": bool(r["pacemaker"])} for _,r in sig_edit.iterrows() }
else:
    st.info("Add steps above to enable signals/stores editor.")
