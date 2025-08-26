
import streamlit as st, plotly.graph_objects as go, yaml, os
st.title("03c — Sector KPIs")
bm = yaml.safe_load(open("templates.yaml","r",encoding="utf-8")).get("profiles",{}).get(st.session_state.get("profile_key"),{}).get("benchmarks",{})
labels = []
vals = []
tgt = []
profile = st.session_state.get("profile_key","")

if profile == "defense_unmanned":
    # Defense-specific fields
    fields = [
        ("OTD %","otd_target_pct",85.0),
        ("Supplier OTD %","supplier_otd_target_pct",80.0),
        ("Takt Adherence %","takt_adherence_pct",90.0),
        ("FPY %","fpy_best",96.0),
        ("FAI Pass %","fai_pass_target_pct",92.0),
        ("NCR per 1k units (lower better)","ncr_per_k_units_target",12.0),
        ("MTBF (hrs)","mtbf_hours_target",300.0),
        ("Test First-Pass %","test_pass_first_time_pct",85.0),
        ("ECO cycle (days) (lower better)","eco_cycle_days_target",12.0),
    ]
else:
    # Generic manufacturing KPIs
    fields = [
        ("OTD %","otd_target_pct",90.0),
        ("Takt Adherence %","takt_adherence_pct",95.0),
        ("FPY %","fpy_best",98.0),
        ("Changeover min (lower better)","chg_min",20.0),
        ("DIO (lower better)","inventory_days",45.0),
    ]

for label, key, default in fields:
    labels.append(label)
    current = st.number_input(label, value=float(default), step=1.0)
    vals.append(current)
    tgt.append(bm.get(key, default))

def norm(key, cur, target):
    key = key.lower()
    if "lower better" in key:
        return max(0.0, min(1.0, target / max(cur, 1e-6)))
    else:
        return max(0.0, min(1.0, cur / max(target, 1e-6)))

norm_vals = [norm(labels[i], vals[i], tgt[i]) for i in range(len(labels))]
bench = [1.0]*len(labels)

tab1, tab2 = st.tabs(["Radar", "Bars vs. Target"])
with tab1:
    fig = go.Figure()
    fig.add_trace(go.Scatterpolar(r=bench, theta=labels, fill='toself', name='Target'))
    fig.add_trace(go.Scatterpolar(r=norm_vals, theta=labels, fill='toself', name='Current'))
    fig.update_layout(height=500, polar=dict(radialaxis=dict(visible=True, range=[0,1])), title="Sector KPIs — Normalized vs. Target")
    st.plotly_chart(fig, use_container_width=True)
with tab2:
    bars = go.Figure()
    for i,k in enumerate(labels):
        bars.add_trace(go.Bar(name=k, x=["Current","Target"], y=[vals[i], tgt[i]]))
    bars.update_layout(barmode="group", height=520, title="KPIs vs. Target"); st.plotly_chart(bars, use_container_width=True)

os.makedirs("_charts", exist_ok=True)
try:
    fig.write_image("_charts/sector_kpis_radar.png")
    bars.write_image("_charts/sector_kpis_bars.png")
    k = st.session_state.get("kpi_imgs", {})
    k["sector_kpis_radar"] = "_charts/sector_kpis_radar.png"
    k["sector_kpis_bars"] = "_charts/sector_kpis_bars.png"
    st.session_state["kpi_imgs"] = k
    st.success("Saved KPI charts for export.")
except Exception as e:
    st.warning(f"Could not save KPI images: {e}")
