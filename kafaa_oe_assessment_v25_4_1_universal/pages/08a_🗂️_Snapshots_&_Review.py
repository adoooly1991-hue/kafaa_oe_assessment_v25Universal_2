
import streamlit as st, json, os, time, datetime as dt, pandas as pd
st.title("08a — Snapshots & Review Notes")
name = st.text_input("Snapshot name", f"Run-{int(time.time())}")
if st.button("Save current state"):
    os.makedirs("_snapshots", exist_ok=True)
    keep={}
    for k,v in st.session_state.items():
        try: json.dumps(v); keep[k]=v
        except Exception: pass
    path = f"_snapshots/{name}.json"
    with open(path,"w",encoding="utf-8") as f: json.dump({"saved_at": dt.datetime.utcnow().isoformat()+"Z", "state": keep}, f, ensure_ascii=False, indent=2)
    st.success(f"Saved: {path}")
files = sorted([f for f in os.listdir("_snapshots")] if os.path.exists("_snapshots") else [])
if files:
    pick = st.selectbox("Choose snapshot", files)
    if st.button("Preview snapshot metrics"):
        data = json.load(open(f"_snapshots/{pick}","r",encoding="utf-8")); state = data["state"]
        row = {"Savings total": state.get("savings",{}).get("total"), "Takt (s)": state.get("takt_sec"), "Bottleneck CT (s)": max([r.get("ct",0) for r in state.get("ct_table",[])] or [0]), "Inventory (SAR)": state.get("financials_inventory")}
        st.table(pd.DataFrame([row]))
else:
    st.info("No snapshots yet.")
st.subheader("Review Notes")
df = st.session_state.get("review_notes_df") or pd.DataFrame([{"anchor":"Step","ref":"Assembly","note":"Check fixture wear","severity":"M"}])
edit = st.data_editor(df, num_rows="dynamic", use_container_width=True)
st.session_state["review_notes_df"] = edit; st.session_state["review_notes"] = edit.to_dict("records")
