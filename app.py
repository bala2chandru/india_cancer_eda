import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import warnings
warnings.filterwarnings('ignore')

st.set_page_config(
    page_title="India Cancer Registry 2022–2025",
    page_icon="🎗️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ── MEDICAL CLINICAL THEME CSS ────────────────────────────────────────
st.markdown("""
<style>
  @import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@300;400;500;600&family=IBM+Plex+Mono:wght@400;500&display=swap');

  html, body, [class*="css"] {
    font-family: 'IBM Plex Sans', sans-serif;
    background-color: #F0F4F8;
    color: #1A2B3C;
  }

  /* ── TOP BANNER ── */
  .registry-banner {
    background: linear-gradient(135deg, #0D3B66 0%, #1A6B8A 60%, #0D3B66 100%);
    border-radius: 4px;
    padding: 28px 36px;
    margin-bottom: 20px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    border-left: 6px solid #E63946;
  }
  .banner-title {
    color: #FFFFFF;
    font-size: 1.7rem;
    font-weight: 600;
    letter-spacing: 0.02em;
    margin: 0;
  }
  .banner-sub {
    color: #A8D5E8;
    font-size: 0.85rem;
    font-family: 'IBM Plex Mono', monospace;
    margin-top: 4px;
    letter-spacing: 0.06em;
    text-transform: uppercase;
  }
  .banner-badge {
    background: #E63946;
    color: white;
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.75rem;
    padding: 6px 14px;
    border-radius: 2px;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    font-weight: 500;
  }

  /* ── STAT CARDS ── */
  .stat-row { display: flex; gap: 12px; margin-bottom: 20px; }
  .stat-card {
    background: #FFFFFF;
    border: 1px solid #D1DCE8;
    border-top: 3px solid #1A6B8A;
    border-radius: 3px;
    padding: 16px 20px;
    flex: 1;
    min-width: 0;
  }
  .stat-card.red   { border-top-color: #E63946; }
  .stat-card.green { border-top-color: #2A9D8F; }
  .stat-card.amber { border-top-color: #E9C46A; }
  .stat-card.navy  { border-top-color: #0D3B66; }
  .stat-label {
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.68rem;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: #5A7A96;
    margin-bottom: 6px;
  }
  .stat-value {
    font-size: 1.8rem;
    font-weight: 600;
    color: #0D3B66;
    line-height: 1;
  }
  .stat-sub {
    font-size: 0.75rem;
    color: #5A7A96;
    margin-top: 4px;
  }

  /* ── SECTION LABELS ── */
  .section-label {
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.7rem;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: #E63946;
    font-weight: 500;
    margin-bottom: 6px;
    margin-top: 4px;
  }
  .section-title {
    font-size: 1.15rem;
    font-weight: 600;
    color: #0D3B66;
    margin-bottom: 16px;
    padding-bottom: 8px;
    border-bottom: 1px solid #D1DCE8;
  }

  /* ── FILTER PILL ROW ── */
  .filter-bar {
    background: #FFFFFF;
    border: 1px solid #D1DCE8;
    border-radius: 3px;
    padding: 14px 20px;
    margin-bottom: 20px;
    display: flex;
    gap: 16px;
    align-items: center;
    flex-wrap: wrap;
  }
  .filter-label {
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.68rem;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: #5A7A96;
  }

  /* ── CHART PANEL ── */
  .chart-panel {
    background: #FFFFFF;
    border: 1px solid #D1DCE8;
    border-radius: 3px;
    padding: 20px;
    margin-bottom: 16px;
  }
  .chart-label {
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.65rem;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: #5A7A96;
    margin-bottom: 4px;
  }
  .chart-title {
    font-size: 0.95rem;
    font-weight: 600;
    color: #0D3B66;
    margin-bottom: 12px;
  }

  /* ── DISCLAIMER ── */
  .disclaimer {
    background: #FFF8E1;
    border-left: 3px solid #E9C46A;
    border-radius: 2px;
    padding: 10px 16px;
    font-size: 0.8rem;
    color: #7A5C00;
    margin-bottom: 20px;
    font-family: 'IBM Plex Sans', sans-serif;
  }

  /* ── TABS OVERRIDE ── */
  .stTabs [data-baseweb="tab-list"] {
    background: #FFFFFF;
    border-bottom: 2px solid #D1DCE8;
    border-radius: 0;
    gap: 0;
  }
  .stTabs [data-baseweb="tab"] {
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.72rem;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: #5A7A96;
    padding: 12px 20px;
    border-bottom: 2px solid transparent;
    margin-bottom: -2px;
  }
  .stTabs [aria-selected="true"] {
    color: #E63946 !important;
    border-bottom: 2px solid #E63946 !important;
    background: transparent !important;
  }

  /* ── HIDE DEFAULT STREAMLIT CHROME ── */
  #MainMenu, footer, header { visibility: hidden; }
  .block-container { padding-top: 1rem; padding-bottom: 1rem; }
</style>
""", unsafe_allow_html=True)

# ── LOAD DATA ─────────────────────────────────────────────────────────
@st.cache_data
def load_data():
    df = pd.read_csv('india_cancer_patients_2022_2025.csv')
    df['Diagnosis_Date']  = pd.to_datetime(df['Diagnosis_Date'])
    df['Diagnosis_Year']  = df['Diagnosis_Date'].dt.year
    df['Diagnosis_Month'] = df['Diagnosis_Date'].dt.month
    df['Stage_Num'] = df['Stage'].map({'Stage I':1,'Stage II':2,'Stage III':3,'Stage IV':4})
    df['Deceased']  = (df['Status'] == 'Deceased').astype(int)
    df['Age_Group'] = pd.cut(df['Age'], bins=[0,20,40,60,80,100],
                             labels=['0–20','21–40','41–60','61–80','81+'])
    return df

df = load_data()

# ── CLINICAL COLOUR PALETTE ───────────────────────────────────────────
NAVY    = '#0D3B66'
TEAL    = '#1A6B8A'
RED     = '#E63946'
GREEN   = '#2A9D8F'
AMBER   = '#E9C46A'
SLATE   = '#5A7A96'
LTGRAY  = '#D1DCE8'
BG      = '#F0F4F8'
WHITE   = '#FFFFFF'

STAGE_COLORS = {
    'Stage I':   GREEN,
    'Stage II':  AMBER,
    'Stage III': '#F4A261',
    'Stage IV':  RED
}
GENDER_COLORS = {'Female': RED, 'Male': TEAL}
CANCER_PALETTE = px.colors.qualitative.Set2

def clinical_fig(fig, height=380):
    fig.update_layout(
        height=height,
        plot_bgcolor=WHITE,
        paper_bgcolor=WHITE,
        font=dict(family='IBM Plex Sans', color='#1A2B3C', size=12),
        margin=dict(l=10, r=10, t=30, b=10),
        legend=dict(
            bgcolor='rgba(0,0,0,0)',
            bordercolor=LTGRAY,
            borderwidth=1,
            font=dict(size=11)
        ),
        xaxis=dict(gridcolor='#E8EEF4', linecolor=LTGRAY, tickfont=dict(size=11)),
        yaxis=dict(gridcolor='#E8EEF4', linecolor=LTGRAY, tickfont=dict(size=11)),
    )
    return fig

# ── BANNER ────────────────────────────────────────────────────────────
st.markdown("""
<div class="registry-banner">
  <div>
    <div class="banner-title">🎗️ India Cancer Patient Registry</div>
    <div class="banner-sub">Epidemiological Analysis &nbsp;·&nbsp; 2022 – 2025 &nbsp;·&nbsp; 100,000 Records</div>
  </div>
  <div class="banner-badge">Research Dashboard</div>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="disclaimer">
  ⚠️ <strong>Research purposes only.</strong>
  This dashboard is for public health awareness and data science portfolio use.
  Not intended for clinical decision-making.
</div>
""", unsafe_allow_html=True)

# ── FILTER BAR ────────────────────────────────────────────────────────
with st.expander("🔽  Filters", expanded=True):
    fc1, fc2, fc3, fc4, fc5, fc6 = st.columns(6)
    sel_state    = fc1.selectbox("State",        ["All"] + sorted(df['State'].unique()))
    sel_cancer   = fc2.selectbox("Cancer Type",  ["All"] + sorted(df['Cancer_Type'].unique()))
    sel_stage    = fc3.selectbox("Stage",        ["All", "Stage I","Stage II","Stage III","Stage IV"])
    sel_treat    = fc4.selectbox("Treatment",    ["All"] + sorted(df['Treatment_Type'].unique()))
    sel_gender   = fc5.selectbox("Gender",       ["All", "Female", "Male"])
    sel_status   = fc6.selectbox("Status",       ["All", "Alive", "Deceased"])

    yc1, yc2 = st.columns([1, 5])
    sel_year = yc1.selectbox("Year", ["All"] + sorted(df['Diagnosis_Year'].unique()))
    age_rng  = yc2.slider("Age Range", 1, 95, (1, 95))

fdf = df.copy()
if sel_state  != "All": fdf = fdf[fdf['State']          == sel_state]
if sel_cancer != "All": fdf = fdf[fdf['Cancer_Type']    == sel_cancer]
if sel_stage  != "All": fdf = fdf[fdf['Stage']          == sel_stage]
if sel_treat  != "All": fdf = fdf[fdf['Treatment_Type'] == sel_treat]
if sel_gender != "All": fdf = fdf[fdf['Gender']         == sel_gender]
if sel_status != "All": fdf = fdf[fdf['Status']         == sel_status]
if sel_year   != "All": fdf = fdf[fdf['Diagnosis_Year'] == int(sel_year)]
fdf = fdf[(fdf['Age'] >= age_rng[0]) & (fdf['Age'] <= age_rng[1])]

# ── STAT CARDS ────────────────────────────────────────────────────────
mort_rate  = (fdf['Status'] == 'Deceased').mean() * 100 if len(fdf) > 0 else 0
avg_surv   = fdf['Survival_Months'].mean() if len(fdf) > 0 else 0
alive_pct  = (fdf['Status'] == 'Alive').mean() * 100 if len(fdf) > 0 else 0
stage4_pct = (fdf['Stage'] == 'Stage IV').mean() * 100 if len(fdf) > 0 else 0
avg_age    = fdf['Age'].mean() if len(fdf) > 0 else 0
top_cancer = fdf['Cancer_Type'].value_counts().idxmax() if len(fdf) > 0 else "—"

st.markdown(f"""
<div class="stat-row">
  <div class="stat-card navy">
    <div class="stat-label">Total Patients</div>
    <div class="stat-value">{len(fdf):,}</div>
    <div class="stat-sub">of {len(df):,} records</div>
  </div>
  <div class="stat-card red">
    <div class="stat-label">Mortality Rate</div>
    <div class="stat-value">{mort_rate:.1f}%</div>
    <div class="stat-sub">{int(fdf['Deceased'].sum()):,} deceased</div>
  </div>
  <div class="stat-card green">
    <div class="stat-label">Survival Rate</div>
    <div class="stat-value">{alive_pct:.1f}%</div>
    <div class="stat-sub">{int((fdf['Status']=='Alive').sum()):,} alive</div>
  </div>
  <div class="stat-card">
    <div class="stat-label">Avg Survival</div>
    <div class="stat-value">{avg_surv:.1f}<span style="font-size:1rem;font-weight:400"> mo</span></div>
    <div class="stat-sub">median {fdf['Survival_Months'].median():.1f} mo</div>
  </div>
  <div class="stat-card amber">
    <div class="stat-label">Stage IV Cases</div>
    <div class="stat-value">{stage4_pct:.1f}%</div>
    <div class="stat-sub">late-stage diagnosis</div>
  </div>
  <div class="stat-card">
    <div class="stat-label">Avg Patient Age</div>
    <div class="stat-value">{avg_age:.0f}<span style="font-size:1rem;font-weight:400"> yrs</span></div>
    <div class="stat-sub">top cancer: {top_cancer.split()[0]}</div>
  </div>
</div>
""", unsafe_allow_html=True)

# ── TABS ─────────────────────────────────────────────────────────────
tab1, tab2, tab3, tab4, tab5, tab6, tab7 = st.tabs([
    "OVERVIEW",
    "CANCER TYPES",
    "STAGE",
    "TREATMENT",
    "SURVIVAL",
    "GEOGRAPHY",
    "TRENDS"
])

# ─── TAB 1: OVERVIEW ──────────────────────────────────────────────────
with tab1:
    st.markdown('<div class="section-label">Patient Demographics</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-title">Who are the patients?</div>', unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)
    with c1:
        fig = px.histogram(fdf, x='Age', nbins=40, color_discrete_sequence=[TEAL])
        fig.add_vline(x=fdf['Age'].mean(), line_dash='dash', line_color=RED,
                      annotation_text=f"Avg {fdf['Age'].mean():.0f}y",
                      annotation_font_color=RED)
        fig.update_layout(title="Age Distribution", bargap=0.05)
        st.plotly_chart(clinical_fig(fig), use_container_width=True)

    with c2:
        gc = fdf['Gender'].value_counts().reset_index()
        gc.columns = ['Gender','Count']
        fig2 = px.pie(gc, values='Count', names='Gender',
                      color='Gender', color_discrete_map=GENDER_COLORS, hole=0.52)
        fig2.update_traces(textinfo='label+percent', textfont_size=12)
        fig2.update_layout(title="Gender Split", showlegend=False)
        st.plotly_chart(clinical_fig(fig2), use_container_width=True)

    with c3:
        status_df = fdf['Status'].value_counts().reset_index()
        status_df.columns = ['Status','Count']
        fig3 = px.pie(status_df, values='Count', names='Status',
                      color='Status',
                      color_discrete_map={'Alive': GREEN, 'Deceased': RED},
                      hole=0.52)
        fig3.update_traces(textinfo='label+percent', textfont_size=12)
        fig3.update_layout(title="Patient Status", showlegend=False)
        st.plotly_chart(clinical_fig(fig3), use_container_width=True)

    c4, c5 = st.columns(2)
    with c4:
        ag = fdf.groupby('Age_Group', observed=True).agg(
            Count=('Patient_ID','count'),
            Mortality=('Deceased','mean')
        ).reset_index()
        ag['Mortality_Pct'] = ag['Mortality'] * 100
        fig4 = go.Figure()
        fig4.add_trace(go.Bar(x=ag['Age_Group'], y=ag['Count'],
                              name='Patients', marker_color=TEAL, opacity=0.85))
        fig4.add_trace(go.Scatter(x=ag['Age_Group'], y=ag['Mortality_Pct'],
                                  name='Mortality %', yaxis='y2',
                                  line=dict(color=RED, width=2.5),
                                  mode='lines+markers', marker=dict(size=7)))
        fig4.update_layout(
            title="Patients & Mortality Rate by Age Group",
            yaxis=dict(title='Patient Count'),
            yaxis2=dict(title='Mortality %', overlaying='y', side='right',
                        showgrid=False),
            legend=dict(orientation='h', y=1.12)
        )
        st.plotly_chart(clinical_fig(fig4, 400), use_container_width=True)

    with c5:
        stage_df = fdf['Stage'].value_counts().reindex(
            ['Stage I','Stage II','Stage III','Stage IV']).reset_index()
        stage_df.columns = ['Stage','Count']
        fig5 = px.bar(stage_df, x='Stage', y='Count', color='Stage',
                      color_discrete_map=STAGE_COLORS, text='Count')
        fig5.update_traces(texttemplate='%{text:,}', textposition='outside')
        fig5.update_layout(title="Stage Distribution", showlegend=False)
        st.plotly_chart(clinical_fig(fig5, 400), use_container_width=True)

# ─── TAB 2: CANCER TYPES ──────────────────────────────────────────────
with tab2:
    st.markdown('<div class="section-label">Oncology</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-title">Cancer type prevalence & patterns</div>', unsafe_allow_html=True)

    c1, c2 = st.columns(2)
    with c1:
        cc = fdf['Cancer_Type'].value_counts().reset_index()
        cc.columns = ['Type','Count']
        fig = px.bar(cc, x='Count', y='Type', orientation='h',
                     color='Count', color_continuous_scale='Blues',
                     text='Count')
        fig.update_traces(texttemplate='%{text:,}', textposition='outside')
        fig.update_layout(title="Cases by Cancer Type", coloraxis_showscale=False,
                          yaxis={'categoryorder':'total ascending'})
        st.plotly_chart(clinical_fig(fig, 430), use_container_width=True)

    with c2:
        cg = fdf.groupby(['Cancer_Type','Gender']).size().reset_index(name='Count')
        fig2 = px.bar(cg, x='Cancer_Type', y='Count', color='Gender',
                      barmode='group', color_discrete_map=GENDER_COLORS,
                      text='Count')
        fig2.update_traces(texttemplate='%{text:,}', textposition='outside', textfont_size=9)
        fig2.update_layout(title="Cancer Type by Gender")
        fig2.update_xaxes(tickangle=35)
        st.plotly_chart(clinical_fig(fig2, 430), use_container_width=True)

    # Mortality rate by cancer type
    mort_ct = fdf.groupby('Cancer_Type')['Deceased'].mean().reset_index()
    mort_ct['Mortality %'] = mort_ct['Deceased'] * 100
    mort_ct = mort_ct.sort_values('Mortality %', ascending=False)
    fig3 = px.bar(mort_ct, x='Cancer_Type', y='Mortality %',
                  color='Mortality %', color_continuous_scale='RdYlGn_r',
                  text='Mortality %')
    fig3.update_traces(texttemplate='%{text:.1f}%', textposition='outside')
    fig3.update_layout(title="Mortality Rate by Cancer Type (%)",
                       coloraxis_showscale=False)
    fig3.add_hline(y=mort_rate, line_dash='dash', line_color=SLATE,
                   annotation_text=f"Overall avg {mort_rate:.1f}%")
    st.plotly_chart(clinical_fig(fig3, 380), use_container_width=True)

# ─── TAB 3: STAGE ─────────────────────────────────────────────────────
with tab3:
    st.markdown('<div class="section-label">Staging</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-title">Disease stage at diagnosis</div>', unsafe_allow_html=True)

    stage_order = ['Stage I','Stage II','Stage III','Stage IV']
    c1, c2, c3 = st.columns(3)

    with c1:
        ms = fdf.groupby('Stage')['Deceased'].mean().reindex(stage_order).reset_index()
        ms['Mortality %'] = ms['Deceased'] * 100
        fig = px.bar(ms, x='Stage', y='Mortality %', color='Stage',
                     color_discrete_map=STAGE_COLORS, text='Mortality %')
        fig.update_traces(texttemplate='%{text:.1f}%', textposition='outside')
        fig.update_layout(title="Mortality Rate by Stage", showlegend=False)
        st.plotly_chart(clinical_fig(fig), use_container_width=True)

    with c2:
        ss = fdf.groupby('Stage')['Survival_Months'].mean().reindex(stage_order).reset_index()
        fig2 = px.bar(ss, x='Stage', y='Survival_Months', color='Stage',
                      color_discrete_map=STAGE_COLORS, text='Survival_Months')
        fig2.update_traces(texttemplate='%{text:.1f}m', textposition='outside')
        fig2.update_layout(title="Avg Survival by Stage (months)", showlegend=False)
        st.plotly_chart(clinical_fig(fig2), use_container_width=True)

    with c3:
        age_stage = fdf.groupby('Stage')['Age'].mean().reindex(stage_order).reset_index()
        fig3 = px.bar(age_stage, x='Stage', y='Age', color='Stage',
                      color_discrete_map=STAGE_COLORS, text='Age')
        fig3.update_traces(texttemplate='%{text:.1f}y', textposition='outside')
        fig3.update_layout(title="Avg Age at Diagnosis by Stage", showlegend=False)
        st.plotly_chart(clinical_fig(fig3), use_container_width=True)

    # Stage × Cancer type heatmap
    sc_heat = fdf.groupby(['Cancer_Type','Stage']).size().unstack(fill_value=0)
    sc_heat = sc_heat.reindex(columns=stage_order)
    fig4 = px.imshow(sc_heat, color_continuous_scale='Blues',
                     labels={'color':'Patients'},
                     title="Patient Count — Cancer Type × Stage")
    fig4.update_layout(coloraxis_showscale=True)
    st.plotly_chart(clinical_fig(fig4, 430), use_container_width=True)

# ─── TAB 4: TREATMENT ─────────────────────────────────────────────────
with tab4:
    st.markdown('<div class="section-label">Oncology Treatments</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-title">Treatment modalities & outcomes</div>', unsafe_allow_html=True)

    c1, c2 = st.columns(2)
    with c1:
        tc = fdf['Treatment_Type'].value_counts().reset_index()
        tc.columns = ['Treatment','Count']
        fig = px.bar(tc, x='Count', y='Treatment', orientation='h',
                     color='Count', color_continuous_scale='Purples', text='Count')
        fig.update_traces(texttemplate='%{text:,}', textposition='outside')
        fig.update_layout(title="Treatment Distribution",
                          coloraxis_showscale=False,
                          yaxis={'categoryorder':'total ascending'})
        st.plotly_chart(clinical_fig(fig, 420), use_container_width=True)

    with c2:
        mt = fdf.groupby('Treatment_Type')['Deceased'].mean().reset_index()
        mt['Mortality %'] = mt['Deceased'] * 100
        mt = mt.sort_values('Mortality %')
        fig2 = px.bar(mt, x='Mortality %', y='Treatment_Type', orientation='h',
                      color='Mortality %', color_continuous_scale='RdYlGn_r',
                      text='Mortality %')
        fig2.update_traces(texttemplate='%{text:.1f}%', textposition='outside')
        fig2.update_layout(title="Mortality Rate by Treatment (%)",
                           coloraxis_showscale=False)
        fig2.add_vline(x=mort_rate, line_dash='dash', line_color=SLATE)
        st.plotly_chart(clinical_fig(fig2, 420), use_container_width=True)

    # Avg survival by treatment
    st_surv = fdf.groupby('Treatment_Type')['Survival_Months'].mean().sort_values(ascending=False).reset_index()
    fig3 = px.bar(st_surv, x='Treatment_Type', y='Survival_Months',
                  color='Survival_Months', color_continuous_scale='Teal',
                  text='Survival_Months',
                  labels={'Survival_Months':'Avg Survival (Months)'})
    fig3.update_traces(texttemplate='%{text:.1f}m', textposition='outside')
    fig3.update_layout(title="Avg Survival Months by Treatment",
                       coloraxis_showscale=False)
    st.plotly_chart(clinical_fig(fig3, 380), use_container_width=True)

# ─── TAB 5: SURVIVAL ──────────────────────────────────────────────────
with tab5:
    st.markdown('<div class="section-label">Prognosis</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-title">Survival patterns across cohorts</div>', unsafe_allow_html=True)

    c1, c2 = st.columns(2)
    with c1:
        fig = go.Figure()
        for status, color in [('Alive', GREEN), ('Deceased', RED)]:
            sub = fdf[fdf['Status'] == status]['Survival_Months']
            fig.add_trace(go.Histogram(x=sub, name=status, opacity=0.7,
                                       marker_color=color, nbinsx=40))
        fig.update_layout(barmode='overlay', title='Survival Distribution by Status',
                          xaxis_title='Months', yaxis_title='Patients')
        st.plotly_chart(clinical_fig(fig, 400), use_container_width=True)

    with c2:
        sc = fdf.groupby('Cancer_Type')['Survival_Months'].mean().sort_values(ascending=False).reset_index()
        fig2 = px.bar(sc, x='Survival_Months', y='Cancer_Type', orientation='h',
                      color='Survival_Months', color_continuous_scale='Teal',
                      text='Survival_Months',
                      labels={'Survival_Months':'Avg Survival (Mo)','Cancer_Type':''})
        fig2.update_traces(texttemplate='%{text:.1f}m', textposition='outside')
        fig2.update_layout(title="Avg Survival by Cancer Type",
                           coloraxis_showscale=False,
                           yaxis={'categoryorder':'total ascending'})
        st.plotly_chart(clinical_fig(fig2, 400), use_container_width=True)

    # Survival by age group
    ag_surv = fdf.groupby('Age_Group', observed=True)['Survival_Months'].mean().reset_index()
    fig3 = px.bar(ag_surv, x='Age_Group', y='Survival_Months',
                  color='Survival_Months', color_continuous_scale='RdYlGn',
                  text='Survival_Months',
                  labels={'Age_Group':'Age Group','Survival_Months':'Avg Survival (Mo)'})
    fig3.update_traces(texttemplate='%{text:.1f}m', textposition='outside')
    fig3.update_layout(title="Avg Survival by Age Group", coloraxis_showscale=False)
    st.plotly_chart(clinical_fig(fig3, 370), use_container_width=True)

# ─── TAB 6: GEOGRAPHY ─────────────────────────────────────────────────
with tab6:
    st.markdown('<div class="section-label">Geographic Distribution</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-title">State-level epidemiology</div>', unsafe_allow_html=True)

    c1, c2 = st.columns(2)
    with c1:
        ms2 = fdf.groupby('State')['Deceased'].mean().reset_index()
        ms2['Mortality %'] = ms2['Deceased'] * 100
        ms2 = ms2.sort_values('Mortality %', ascending=False)
        fig = px.bar(ms2, x='Mortality %', y='State', orientation='h',
                     color='Mortality %', color_continuous_scale='RdYlGn_r',
                     text='Mortality %')
        fig.update_traces(texttemplate='%{text:.1f}%', textposition='outside')
        fig.add_vline(x=mort_rate, line_dash='dash', line_color=SLATE,
                      annotation_text=f"Avg {mort_rate:.1f}%")
        fig.update_layout(title="Mortality Rate by State",
                          coloraxis_showscale=False)
        st.plotly_chart(clinical_fig(fig, 430), use_container_width=True)

    with c2:
        ss2 = fdf.groupby('State')['Survival_Months'].mean().sort_values(ascending=False).reset_index()
        fig2 = px.bar(ss2, x='Survival_Months', y='State', orientation='h',
                      color='Survival_Months', color_continuous_scale='Teal',
                      text='Survival_Months',
                      labels={'Survival_Months':'Avg Survival (Mo)'})
        fig2.update_traces(texttemplate='%{text:.1f}m', textposition='outside')
        fig2.update_layout(title="Avg Survival by State",
                           coloraxis_showscale=False,
                           yaxis={'categoryorder':'total ascending'})
        st.plotly_chart(clinical_fig(fig2, 430), use_container_width=True)

    # State × Cancer heatmap
    sc2 = fdf.groupby(['State','Cancer_Type']).size().unstack(fill_value=0)
    fig3 = px.imshow(sc2, color_continuous_scale='Blues',
                     labels={'color':'Patients'},
                     title="Patient Count — State × Cancer Type")
    st.plotly_chart(clinical_fig(fig3, 450), use_container_width=True)

# ─── TAB 7: TRENDS ────────────────────────────────────────────────────
with tab7:
    st.markdown('<div class="section-label">Temporal Analysis</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-title">Diagnosis trends over time</div>', unsafe_allow_html=True)

    c1, c2 = st.columns(2)
    with c1:
        yc = fdf['Diagnosis_Year'].value_counts().sort_index().reset_index()
        yc.columns = ['Year','Cases']
        fig = px.bar(yc, x='Year', y='Cases', color='Cases',
                     color_continuous_scale='Blues', text='Cases')
        fig.update_traces(texttemplate='%{text:,}', textposition='outside')
        fig.update_layout(title="New Cases per Year", coloraxis_showscale=False)
        st.plotly_chart(clinical_fig(fig, 380), use_container_width=True)

    with c2:
        my = fdf.groupby('Diagnosis_Year')['Deceased'].mean().reset_index()
        my['Mortality %'] = my['Deceased'] * 100
        fig2 = px.line(my, x='Diagnosis_Year', y='Mortality %',
                       markers=True, color_discrete_sequence=[RED],
                       labels={'Diagnosis_Year':'Year'})
        fig2.update_traces(line_width=2.5, marker_size=8)
        fig2.update_layout(title="Mortality Rate Trend by Year (%)")
        st.plotly_chart(clinical_fig(fig2, 380), use_container_width=True)

    # Top 5 cancer types yearly
    top5 = fdf['Cancer_Type'].value_counts().head(5).index.tolist()
    cy = fdf[fdf['Cancer_Type'].isin(top5)].groupby(
        ['Diagnosis_Year','Cancer_Type']).size().reset_index(name='Count')
    fig3 = px.line(cy, x='Diagnosis_Year', y='Count', color='Cancer_Type',
                   markers=True,
                   labels={'Diagnosis_Year':'Year','Count':'Cases'},
                   color_discrete_sequence=px.colors.qualitative.Set2)
    fig3.update_traces(line_width=2)
    fig3.update_layout(title="Top 5 Cancer Types — Yearly Trend")
    st.plotly_chart(clinical_fig(fig3, 400), use_container_width=True)

    # Monthly
    mc = fdf['Diagnosis_Month'].value_counts().sort_index().reset_index()
    mc.columns = ['Month','Count']
    month_map = {1:'Jan',2:'Feb',3:'Mar',4:'Apr',5:'May',6:'Jun',
                 7:'Jul',8:'Aug',9:'Sep',10:'Oct',11:'Nov',12:'Dec'}
    mc['Month_Name'] = mc['Month'].map(month_map)
    fig4 = px.bar(mc, x='Month_Name', y='Count',
                  color='Count', color_continuous_scale='Blues',
                  labels={'Month_Name':'Month'},
                  text='Count')
    fig4.update_traces(texttemplate='%{text:,}', textposition='outside')
    fig4.update_layout(title="Diagnoses by Month", coloraxis_showscale=False)
    st.plotly_chart(clinical_fig(fig4, 370), use_container_width=True)

# ── RAW DATA ──────────────────────────────────────────────────────────
st.markdown("---")
with st.expander("📋  Patient Records (sample 500 rows)"):
    show_cols = ['Patient_ID','Age','Gender','State','Cancer_Type',
                 'Stage','Treatment_Type','Survival_Months','Status','Diagnosis_Date']
    st.dataframe(fdf[show_cols].head(500), use_container_width=True)
    csv = fdf[show_cols].head(5000).to_csv(index=False)
    st.download_button("⬇️  Download CSV (5K rows)", data=csv,
                       file_name="india_cancer_filtered.csv", mime="text/csv")