
import streamlit as st
st.title("09 — Value Chain Assessment")
st.caption("Identify top wastes per stage; photos feed Evidence.")
stages = ["Ordering","Inbound","Raw Storage","Issue to Prod","Forming","Assembly","Welding","Coating","FG Storage","Outbound","Shipping"]
def do_stage(name):
    with st.expander(f"📦 {name}"):
        late = st.selectbox("Late deliveries common?", ["No","Sometimes","Often"], key=f"late_{name}")
        inv_age = st.slider("Inventory age (days)", 0, 180, 45, key=f"age_{name}")
        travel = st.slider("Internal travel distance (m)", 0, 1000, 100, key=f"travel_{name}")
        fpy = st.slider("FPY (%)", 50.0, 100.0, 95.0, 0.5, key=f"fpy_{name}")
        chg = st.number_input("Changeover (min)", value=20.0, step=5.0, key=f"chg_{name}")
        wip = st.number_input("WIP (units)", value=0.0, step=10.0, key=f"wip_{name}")
        score = {}
        if late!="No": score["waiting"]= 5 if late=="Sometimes" else 10
        if inv_age>60 or wip>50: score["inventory"]= (inv_age/10)+(wip/20)
        if travel>200: score["transportation"]= travel/100
        if fpy<98: score["defects"]= (98-fpy)
        if chg>30: score["waiting"]= score.get("waiting",0)+ (chg/10)
        top = sorted(score.items(), key=lambda x: x[1], reverse=True)[:3]
        st.write("Top mudas: ", ", ".join([w for w,_ in top]) or "None")
        st.session_state.setdefault("value_chain_wastes", {})[name] = top
        photos = st.file_uploader(f"Photo(s) for {name}", type=["png","jpg","jpeg"], accept_multiple_files=True, key=f"photo_{name}")
        if photos:
            import os
            os.makedirs("_evidence", exist_ok=True)
            paths = []
            for f in photos:
                p = f"_evidence/{name}_{f.name}"; open(p,"wb").write(f.read()); paths.append(p)
            st.session_state.setdefault("evidence_paths", []).extend(paths); st.success(f"Saved {len(paths)} photo(s).")
for s in stages: do_stage(s)
