
import streamlit as st, plotly.graph_objects as go, os
st.title("05b — Material Flow (Sankey)")
steps = [r.get("step") for r in st.session_state.get("ct_table", [])]
if len(steps) >= 2:
    labels = steps
    src = list(range(len(steps)-1)); tgt = list(range(1,len(steps))); val = [1]*len(src)
    fig = go.Figure(go.Sankey(node=dict(label=labels), link=dict(source=src, target=tgt, value=val)))
    fig.update_layout(title="End-to-End Flow", height=380); st.plotly_chart(fig, use_container_width=True)
    os.makedirs("_charts", exist_ok=True)
    try: fig.write_image("_charts/sankey.png"); st.session_state.setdefault("kpi_imgs", {})["sankey"] = "_charts/sankey.png"
    except Exception as e: st.warning(f"Could not save: {e}")
else:
    st.info("Add at least 2 steps in VSM Diagram.")
