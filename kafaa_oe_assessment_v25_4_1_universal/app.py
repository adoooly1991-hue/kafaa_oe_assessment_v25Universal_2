import os
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent
os.chdir(BASE_DIR)

import streamlit as st, yaml, plotly.graph_objects as go, glob
st.set_page_config(page_title='Kafaa OE Assessment — v25.4.1 Universal', layout='wide')

# ---- THEME / BRAND ----
BRAND_PRIMARY = '#C00000'
st.markdown("""
<style>
:root{--k-primary:#C00000;--k-muted:#f7f7f9}
.block-container{padding-top:0.6rem}
.hero{background: linear-gradient(90deg, rgba(192,0,0,.08), rgba(192,0,0,.02)); border:1px solid #eee; border-radius:18px; padding:18px 22px; margin-bottom:8px;}
.k-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}
.k-card{background:white;border-radius:14px;padding:14px 16px;box-shadow:0 2px 10px rgba(0,0,0,.06);border:1px solid #eee}
.k-link{font-weight:600;color:#111}
.badge{display:inline-block; background:#fff2f2; border:1px solid #ffd4d4; color:#C00000; padding:2px 8px; border-radius:999px; font-size:.8rem; margin-left:6px}
.hint{color:#555; font-size:.92rem}
.divider{height:1px;background:#eee;margin:8px 0 14px 0}
.small{font-size:.85rem;color:#666}
</style>
""", unsafe_allow_html=True)

# ---- PROFILE PICKER ----
templates = yaml.safe_load(open('templates.yaml','r',encoding='utf-8'))
profiles = templates.get('profiles',{})
default_idx = list(profiles.keys()).index('defense_unmanned') if 'defense_unmanned' in profiles else 0

col_logo, col_title, col_profile = st.columns([1,3,2])
with col_logo:
    if Path('assets/kafaa_logo.png').exists():
        st.image('assets/kafaa_logo.png', use_column_width=True)
with col_title:
    st.markdown('<div class="hero"><h1 style="margin:0">Kafaa • OE Assessment</h1><div class="small">v25.4.1 • Universal — One app, multiple industries (incl. Defense)</div></div>', unsafe_allow_html=True)
with col_profile:
    profile_key = st.selectbox('Industry profile', options=list(profiles.keys()), index=default_idx, format_func=lambda k: profiles[k]['label'])
st.session_state['profile_key'] = profile_key

# ---- READINESS / PROGRESS ----
checks = {
    'Data': bool(any(k.startswith('financials_') and v for k,v in st.session_state.items())),
    'Product': bool(st.session_state.get('champion_product_name')),
    'VSM': bool(len(st.session_state.get('ct_table',[]))>=2),
    'Dashboards': bool(st.session_state.get('kpi_imgs',{}).get('ct_vs_takt')),
    'Impact': bool(st.session_state.get('wf_imgs')),
    'Observations': bool(st.session_state.get('observations')),
    'Export': False,
}
progress = int(100 * sum(1 for v in checks.values() if v) / len(checks))

def donut(value, label):
    fig = go.Figure(go.Pie(values=[value, 100-value], hole=.72, sort=False, direction='clockwise', textinfo='none'))
    fig.update_traces(marker=dict(colors=[BRAND_PRIMARY, '#eee']), hoverinfo='skip')
    fig.update_layout(margin=dict(l=0,r=0,t=0,b=0), showlegend=False, height=160, annotations=[dict(text=f"<b>{value}%</b><br><span style='font-size:12px;color:#666'>{label}</span>", x=0.5, y=0.5, showarrow=False)])
    return fig

c1,c2,c3 = st.columns([1,1,1])
with c1: st.plotly_chart(donut(progress, 'Readiness'), use_container_width=True)
takt = st.session_state.get('takt_sec')
ct = max([r.get('ct',0) for r in st.session_state.get('ct_table',[])], default=0)
with c2:
    fig = go.Figure()
    if takt:
        fig.add_bar(x=['Bottleneck CT','Takt'], y=[ct or 0, takt], width=[0.5,0.5])
    else:
        fig.add_bar(x=['Bottleneck CT'], y=[ct or 0])
    fig.update_layout(title='CT vs. Takt (live)', height=160, margin=dict(l=10,r=10,t=30,b=10))
    st.plotly_chart(fig, use_container_width=True)
with c3:
    total_sav = (st.session_state.get('savings',{}) or {}).get('total', 0)
    fig2 = go.Figure(go.Indicator(mode='number+delta', value=total_sav, number={'valueformat':',.0f'}, title={'text':'Potential Savings (SAR/yr)'}))
    fig2.update_layout(height=160, margin=dict(l=10,r=10,t=30,b=10))
    st.plotly_chart(fig2, use_container_width=True)

# ---- QUICK START WIZARD (compact) ----
with st.expander('🚀 Quick start wizard (3 steps)'):
    w1, w2, w3 = st.columns(3)
    with w1:
        st.write('**1) Data & Product**')
        st.page_link('pages/01a_📥_Data_Collection.py', label='Upload or type Financials', icon='📥')
        st.page_link('pages/02_📦_Product_&_Financials.py', label='Select Champion Product', icon='📦')
    with w2:
        st.write('**2) Map the Flow**')
        st.page_link('pages/05_🗺️_VSM_Diagram.py', label='VSM Diagram & CTs', icon='🗺️')
        st.page_link('pages/01b_🧭_Guided_Questionnaire.py', label='Guided Questionnaire', icon='🧭')
        if profile_key == 'defense_unmanned':
            st.page_link('pages/01c_🧭_Defense_Questionnaire.py', label='Defense Questionnaire', icon='🛡️')
    with w3:
        st.write('**3) See Impact & Export**')
        st.page_link('pages/03a_📈_Executive_Dashboard.py', label='Executive Dashboard', icon='📈')
        st.page_link('pages/03b_💥_Impact_Waterfalls.py', label='Impact Waterfalls', icon='💥')
        st.page_link('pages/08_📤_Export.py', label='Export PPTX/PDF', icon='📤')

# ---- MODULE MAP (clickable cards) ----
st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
st.subheader('Your assessment journey')
colA, colB, colC = st.columns(3)

def step_card(title, desc, link, icon):
    st.markdown(f"<div class='k-card'><div><span>{icon}</span> <span class='k-link'>{title}</span> <div class='small'>{desc}</div></div></div>", unsafe_allow_html=True)
    st.page_link(link, label='Open', icon='➡️')

with colA:
    step_card('01 • Data Collection', 'Paste/import financials & material flow. Auto-recognizers fill fields.', 'pages/01a_📥_Data_Collection.py', '🧾')
with colB:
    step_card('02 • Product & Financials', 'Pick the champion product; compute cash ratio and margin context.', 'pages/02_📦_Product_&_Financials.py', '📦')
with colC:
    step_card('03 • Dashboards', 'CT vs. Takt, sector KPIs, and Impact waterfalls.', 'pages/03a_📈_Executive_Dashboard.py', '📊')

colD, colE, colF = st.columns(3)
with colD:
    step_card('04 • Compliance & Traceability', 'Certs, supplier OTD, calibration, traceability; defense extras optional.', 'pages/04b_📏_Compliance_&_Traceability.py', '📏')
with colE:
    step_card('05 • VSM Diagram', 'Define steps/CTs, set Push/Pull, Supermarket/FIFO/Pacemaker.', 'pages/05_🗺️_VSM_Diagram.py', '🗺️')
with colF:
    step_card('06 • Value Chain', 'Top 3 wastes per stage; attach photo evidence.', 'pages/09_🧱_Value_Chain_Assessment.py', '🧱')

colG, colH, colI = st.columns(3)
with colG:
    step_card('07 • Observations', 'Auto‑narrated PQCDSM with Gemba voice; edit & enrich costs.', 'pages/06_📝_Observations.py', '📝')
with colH:
    step_card('08 • Countermeasures (PACE)', 'Auto‑rank Now/Next/Later based on PACE weighting.', 'pages/07_🛠️_Countermeasures.py', '🛠️')
with colI:
    step_card('09 • Export & Snapshots', 'Generate PPTX/PDF with lanes, impact, evidence; save snapshots.', 'pages/08_📤_Export.py', '📤')

# ---- EVIDENCE STRIP ----
thumbs = sorted(glob.glob('_evidence/*'))[:6]
if thumbs:
    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
    st.caption('Recent evidence')
    tcols = st.columns(len(thumbs))
    for i,p in enumerate(thumbs):
        with tcols[i]: st.image(p, use_column_width=True)

# ---- CONTEXT HELP ----
with st.expander('ℹ️ How this works'):
    st.write("""
**Kafaa OE Assessment** guides you from raw inputs to an export-ready report:
1) **Data →** bring financials/material flow or type manually.
2) **Map →** capture the value stream (steps, CTs) and signals/stores.
3) **Diagnose →** questionnaires + KPIs benchmark your performance.
4) **Impact →** waterfalls quantify savings, frozen cash, and sales opportunity.
5) **Decide →** observations (PQCDSM) and **PACE** countermeasures.
6) **Share →** export **PPTX/PDF** with lanes, impact, KPIs, evidence & actions.
    """)