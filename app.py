import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from streamlit_lottie import st_lottie
import requests
import time
from data_engine import get_conflict_data, get_country_war_stats

# Page Configuration
st.set_page_config(
    page_title="WAR WORLD | Conflict Analytics",
    page_icon="⚔️",
    layout="wide",
)

# Load External CSS
with open("styles.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# Helper for Lottie Animations
def load_lottieurl(url: str):
    try:
        r = requests.get(url, timeout=3)
        if r.status_code != 200:
            return None
        return r.json()
    except Exception:
        return None

lottie_war = load_lottieurl("https://lottie.host/85934149-6232-4e08-9fd3-f8a1e2f694a1/U0X1h1zW0l.json")

# --- HEADER SECTION ---
st.markdown('<h1 class="stHeaderTitle">⚔️ WAR WORLD: THE CHRONICLES OF CONFLICT</h1>', unsafe_allow_html=True)
st.markdown("### *Analyzing the Human and Economic Toll of Global Wars*")

# --- SIDEBAR ---
with st.sidebar:
    if lottie_war:
        st_lottie(lottie_war, height=150, key="radar")
    st.markdown("---")
    st.title("🛰️ COMMAND CENTER")
    view_mode = st.radio("SELECT VIEWPORT", ["Global Theater", "Versus Mode", "Conflict Archive", "Impact Analytics"])
    
    st.markdown("---")
    st.info("System Status: OPERATIONAL\nData Source: Curated Historical Records")

# Load Data
df_conflicts = get_conflict_data()
df_countries = get_country_war_stats()

if view_mode == "Global Theater":
    st.markdown('<div class="glass-card"><h2>🌍 GLOBAL THEATER OF OPERATIONS</h2></div>', unsafe_allow_html=True)
    
    col1, col2 = st.columns([3, 1])
    
    with col1:
        # Map Visualization
        fig = px.scatter_map(
            df_conflicts, 
            lat="lat", lon="lon", 
            size="casualties", 
            color="type",
            hover_name="name",
            hover_data=["description"],
            zoom=1,
            map_style="carto-darkmatter",
            title="Active & Historical Conflict Zones",
            height=600,
            color_discrete_sequence=["#ff003c", "#00d4ff", "#ffcc00", "#00ff66"]
        )
        fig.update_layout(margin={"r":0,"t":40,"l":0,"b":0}, paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
        st.plotly_chart(fig, width="stretch")
        
    with col2:
        st.write("#### 📝 Quick Intelligence")
        selected_war = st.selectbox("Detailed Report", df_conflicts["name"].tolist())
        war_info = df_conflicts[df_conflicts["name"] == selected_war].iloc[0]
        
        st.markdown(f"""
        <div class="metric-container">
            <strong>NAME:</strong> {war_info['name']}<br>
            <strong>PERIOD:</strong> {war_info['period']}<br>
            <strong>PARTICIPANTS:</strong> {', '.join(war_info['participants'])}<br>
            <strong>CASUALTIES:</strong> {war_info['casualties']:,}<br>
            <strong>COST:</strong> ${war_info['economic_cost_usd']:,}
        </div>
        """, unsafe_allow_html=True)
        
        st.warning(f"**INTEL:** {war_info['description']}")

elif view_mode == "Versus Mode":
    st.markdown('<div class="glass-card"><h2>⚔️ VERSUS MODE: STRATEGIC COMPARISON</h2></div>', unsafe_allow_html=True)
    
    c1, mid, c2 = st.columns([1, 0.2, 1])
    
    with c1:
        st.subheader("NATION A")
        country_a = st.selectbox("Select Country", df_countries["Country"].tolist(), index=0, key="ca")
        stats_a = df_countries[df_countries["Country"] == country_a].iloc[0]
        st.image(f"https://flagcdn.com/w160/{country_a.lower() if country_a != 'USA' else 'us'}.png", width=100)
        
    with mid:
        st.markdown("<h1 style='text-align:center; padding-top:100px;'>VS</h1>", unsafe_allow_html=True)
        
    with c2:
        st.subheader("NATION B")
        country_b = st.selectbox("Select Country", df_countries["Country"].tolist(), index=1, key="cb")
        stats_b = df_countries[df_countries["Country"] == country_b].iloc[0]
        # Mapping for flag CDN (basic)
        flag_map = {"USA": "us", "Russia": "ru", "Germany": "de", "France": "fr", "UK": "gb", "China": "cn", "Japan": "jp", "Vietnam": "vn", "Iraq": "iq", "Ukraine": "ua"}
        st.image(f"https://flagcdn.com/w160/{flag_map.get(country_b, 'un')}.png", width=100)

    # Comparison Radar Chart or Metrics
    st.markdown("---")
    col_stat1, col_stat2, col_stat3 = st.columns(3)
    
    with col_stat1:
        delta = int(stats_a['Total Wars']) - int(stats_b['Total Wars'])
        st.metric("Total Conflicts", stats_a['Total Wars'], delta=delta)
        st.metric("", stats_b['Total Wars'], delta=-delta, label_visibility="collapsed")
        
    with col_stat2:
        delta_power = stats_a['Military Strength Index'] - stats_b['Military Strength Index']
        st.metric("Power Index (%)", f"{stats_a['Military Strength Index']}%", delta=f"{delta_power:.1f}%")
        st.metric("", f"{stats_b['Military Strength Index']}%", delta=f"{-delta_power:.1f}%", label_visibility="collapsed")

    with col_stat3:
        budget_a = stats_a['Defense Budget (Billion USD)']
        budget_b = stats_b['Defense Budget (Billion USD)']
        st.metric("Defense Budget", f"${budget_a}B", delta=f"${budget_a-budget_b}B")
        st.metric("", f"${budget_b}B", delta=f"${budget_b-budget_a}B", label_visibility="collapsed")

    # Radar Chart
    categories = ['Total Wars', 'Military Strength Index', 'Nuclear Warheads', 'Defense Budget (Scaled)']
    
    fig_radar = go.Figure()
    
    # Scale budget for radar
    val_a = [stats_a['Total Wars'], stats_a['Military Strength Index'], stats_a['Nuclear Warheads']/100, stats_a['Defense Budget (Billion USD)']/10]
    val_b = [stats_b['Total Wars'], stats_b['Military Strength Index'], stats_b['Nuclear Warheads']/100, stats_b['Defense Budget (Billion USD)']/10]

    fig_radar.add_trace(go.Scatterpolar(r=val_a, theta=categories, fill='toself', name=country_a, line_color='#ff003c'))
    fig_radar.add_trace(go.Scatterpolar(r=val_b, theta=categories, fill='toself', name=country_b, line_color='#00d4ff'))

    fig_radar.update_layout(
        polar=dict(radialaxis=dict(visible=True, range=[0, 100], color="#666")),
        showlegend=True,
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(color="#e0e0e0")
    )
    st.plotly_chart(fig_radar, width="stretch")

elif view_mode == "Conflict Archive":
    st.markdown('<div class="glass-card"><h2>📜 CONFLICT ARCHIVE: TIMELINE</h2></div>', unsafe_allow_html=True)
    st.dataframe(df_conflicts, width="stretch")
    
    # Simple Timeline using dots
    fig_timeline = px.scatter(df_conflicts, x="period", y="casualties", size="casualties", color="type", hover_name="name", title="Conflict Magnitude Over Time")
    fig_timeline.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', font=dict(color="#e0e0e0"))
    st.plotly_chart(fig_timeline, width="stretch")

elif view_mode == "Impact Analytics":
    st.markdown('<div class="glass-card"><h2>📊 IMPACT ANALYTICS: THE PRICE OF WAR</h2></div>', unsafe_allow_html=True)
    
    col_a, col_b = st.columns(2)
    
    with col_a:
        fig_pie = px.pie(df_conflicts, values='casualties', names='name', title='Human Toll Distribution', hole=.4, color_discrete_sequence=px.colors.sequential.Reds_r)
        fig_pie.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', font=dict(color="#e0e0e0"))
        st.plotly_chart(fig_pie, width="stretch")
        
    with col_b:
        fig_cost = px.bar(df_conflicts, x='name', y='economic_cost_usd', title='Economic Cost (USD)', color='economic_cost_usd', color_continuous_scale='Blues')
        fig_cost.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', font=dict(color="#e0e0e0"))
        st.plotly_chart(fig_cost, width="stretch")

st.markdown("---")
st.markdown("<p style='text-align: center; color: #666;'>© 2026 WAR WORLD ANALYTICS COMMAND. ALL RIGHTS RESERVED.</p>", unsafe_allow_html=True)
