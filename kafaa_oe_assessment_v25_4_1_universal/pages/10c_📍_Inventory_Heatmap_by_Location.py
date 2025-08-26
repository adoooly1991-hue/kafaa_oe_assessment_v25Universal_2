
import streamlit as st, pandas as pd, plotly.graph_objects as go, os
st.title("10c — Inventory Heatmap by Location (Age × Location)")
file = st.file_uploader("Upload Inventory by Location (CSV/XLSX)", type=["csv","xlsx"])
if file:
    try:
        df = pd.read_csv(file) if file.name.lower().endswith(".csv") else pd.read_excel(file)
        st.dataframe(df.head(), use_container_width=True)
        loc_col = "Location" if "Location" in df.columns else st.selectbox("Location column", df.columns)
        age_col = "AgeBucket" if "AgeBucket" in df.columns else st.selectbox("Age bucket column", df.columns)
        val_col = "Value" if "Value" in df.columns else st.selectbox("Value (SAR) column", df.columns)
        pivot = df.pivot_table(index=age_col, columns=loc_col, values=val_col, aggfunc="sum", fill_value=0.0)
        fig = go.Figure(data=go.Heatmap(z=pivot.values, x=pivot.columns.astype(str), y=pivot.index.astype(str), colorbar_title="SAR"))
        fig.update_layout(title="Inventory Heatmap — Age × Location", height=500); st.plotly_chart(fig, use_container_width=True)
        os.makedirs("_charts", exist_ok=True); p = "_charts/inventory_heatmap_location.png"; fig.write_image(p)
        wc = st.session_state.get("wc_imgs", {}); wc["inv_heatmap_loc"] = p; st.session_state["wc_imgs"] = wc
        st.success("Location heatmap saved for export.")
    except Exception as e:
        st.error(f"Error: {e}")
else: st.info("Upload CSV/XLSX with columns: Location, AgeBucket, Value.")
