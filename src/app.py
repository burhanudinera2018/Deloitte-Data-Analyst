"""
Main Streamlit Application for Daikibo Telemetry Analysis
Run with: streamlit run src/app.py --server.port 8502
"""
import streamlit as st
import sys
import os
import subprocess

# Add src to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.data_loader import load_telemetry_data, add_unhealthy_column, get_data_summary
from src.analyzer import DaikiboAnalyzer
from src.visualizer import DaikiboVisualizer
from src.ai_assistant import DaikiboAIAssistant

# Page config
st.set_page_config(
    page_title="Daikibo Telemetry Analysis",
    page_icon="🏭",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        color: #1E3A8A;
        font-weight: bold;
        margin-bottom: 1rem;
    }
    .sub-header {
        font-size: 1.5rem;
        color: #2563EB;
        font-weight: semi-bold;
        margin-top: 1rem;
        margin-bottom: 0.5rem;
    }
    .metric-card {
        background-color: #F3F4F6;
        border-radius: 10px;
        padding: 1rem;
        text-align: center;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    .insight-box {
        background-color: #EFF6FF;
        border-left: 4px solid #3B82F6;
        padding: 1rem;
        border-radius: 5px;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'selected_factory' not in st.session_state:
    st.session_state.selected_factory = None
if 'ai_insights' not in st.session_state:
    st.session_state.ai_insights = None

# Header
st.markdown('<p class="main-header">🏭 Daikibo Telemetry Analysis</p>', unsafe_allow_html=True)
st.markdown("Analisis data telemetri 4 pabrik Daikibo - Mei 2021")

# Load data
with st.spinner("Loading data..."):
    df = load_telemetry_data()
    df = add_unhealthy_column(df)

# Initialize classes
analyzer = DaikiboAnalyzer(df)
visualizer = DaikiboVisualizer()

# ============= SIDEBAR =============
with st.sidebar:
    st.image("https://img.icons8.com/color/96/000000/factory.png", width=80)
    st.markdown("## 📊 Kontrol Dashboard")
    st.markdown("---")
    
    # Data info
    summary = get_data_summary(df)
    st.markdown("### ℹ️ Info Dataset")
    st.markdown(f"**Total Records:** {summary['total_records']:,}")
    st.markdown(f"**Perangkat Unik:** {summary['unique_devices']}")
    st.markdown(f"**Jenis Mesin:** {summary['device_types']}")
    st.markdown(f"**Periode:** {summary['date_range']}")
    
    st.markdown("---")
    
    # Date filter
    st.markdown("### 📅 Filter Tanggal")
    min_date = df['date'].min()
    max_date = df['date'].max()
    date_range = st.date_input(
        "Rentang Waktu",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date
    )
    
    st.markdown("---")
    
    # ============= AI ASSISTANT SETTINGS =============
    st.markdown("### 🤖 AI Assistant Settings")
    
    # Get available models from Ollama
    try:
        result = subprocess.run(['ollama', 'list'], capture_output=True, text=True)
        lines = result.stdout.strip().split('\n')[1:]  # Skip header
        available_models = []
        for line in lines:
            if line.strip():
                model_name = line.split()[0]
                # Filter out embedding models
                if 'embed' not in model_name.lower():
                    available_models.append(model_name)
    except:
        # Fallback if ollama command fails
        available_models = ['mistral:latest', 'llama2:latest']
    
    if not available_models:
        available_models = ['mistral:latest', 'llama2:latest']
    
    # Model selector
    selected_model = st.selectbox(
        "Pilih Model LLM",
        available_models,
        index=0 if available_models else 0,
        help="Pilih model yang tersedia di Ollama"
    )
    
    # Initialize AI Assistant with selected model
    ai_assistant = DaikiboAIAssistant(model_name=selected_model)
    
    # Show selected model info
    st.info(f"📦 Model: **{selected_model}**")
    
    # Generate Insights button
    if st.button("🔍 Generate Insights", use_container_width=True, type="primary"):
        with st.spinner(f"Menganalisis data dengan {selected_model}..."):
            factory_stats = analyzer.downtime_by_factory()
            device_stats = analyzer.downtime_by_device()
            
            insights = ai_assistant.generate_insights(
                factory_stats, 
                device_stats, 
                st.session_state.selected_factory
            )
            st.session_state.ai_insights = insights
    
    st.markdown("---")
    
    # Export options
    st.markdown("### 📤 Export")
    if st.button("📸 Screenshot Siap", use_container_width=True):
        st.success("Screenshot siap diambil! Pastikan pabrik terburuk sudah dipilih.")
        st.balloons()

# ============= MAIN CONTENT =============
col1, col2 = st.columns(2)

with col1:
    st.markdown('<p class="sub-header">📈 Waktu Henti per Pabrik</p>', unsafe_allow_html=True)
    
    # Calculate factory stats
    factory_stats = analyzer.downtime_by_factory()
    
    # Create chart
    fig1 = visualizer.create_factory_chart(factory_stats)
    
    # Display chart
    st.plotly_chart(fig1, use_container_width=True, key="factory_chart")
    
    # Factory selector
    st.markdown("**Pilih pabrik untuk melihat detail:**")
    factory_options = ['-- Pilih Pabrik --'] + factory_stats['Factory'].tolist()
    selected = st.selectbox(
        "Pabrik",
        factory_options,
        key="factory_selector",
        label_visibility="collapsed"
    )
    
    if selected != '-- Pilih Pabrik --':
        st.session_state.selected_factory = selected
        worst_factory = factory_stats.iloc[0]['Factory']
        if selected == worst_factory:
            st.success(f"✅ Anda telah memilih pabrik dengan kerusakan tertinggi: {worst_factory}")

with col2:
    st.markdown('<p class="sub-header">🔧 Waktu Henti per Perangkat</p>', unsafe_allow_html=True)
    
    # Show device stats based on selection
    if st.session_state.selected_factory:
        st.markdown(f"**Menampilkan data untuk: {st.session_state.selected_factory}**")
        device_stats = analyzer.downtime_by_device(st.session_state.selected_factory)
        title = f"Waktu Henti per Perangkat - {st.session_state.selected_factory}"
    else:
        device_stats = analyzer.downtime_by_device()
        title = "Waktu Henti per Perangkat (Semua Pabrik)"
    
    fig2 = visualizer.create_device_chart(device_stats, title)
    st.plotly_chart(fig2, use_container_width=True, key="device_chart")

# ============= METRICS =============
st.markdown("---")
st.markdown('<p class="sub-header">📊 Ringkasan Metrik</p>', unsafe_allow_html=True)

metrics = analyzer.calculate_metrics()
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown('<div class="metric-card">', unsafe_allow_html=True)
    st.metric("Total Waktu Henti", f"{metrics['total_downtime']:,.0f} menit")
    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    st.markdown('<div class="metric-card">', unsafe_allow_html=True)
    st.metric("Rata-rata Harian", f"{metrics['avg_daily_downtime']:.0f} menit")
    st.markdown('</div>', unsafe_allow_html=True)

with col3:
    st.markdown('<div class="metric-card">', unsafe_allow_html=True)
    st.metric("Pabrik Terburuk", metrics['worst_factory'][:20] + "...")
    st.markdown('</div>', unsafe_allow_html=True)

with col4:
    st.markdown('<div class="metric-card">', unsafe_allow_html=True)
    st.metric("Mesin Terburuk", metrics['worst_device'])
    st.markdown('</div>', unsafe_allow_html=True)

# ============= AI INSIGHTS =============
if st.session_state.ai_insights:
    st.markdown("---")
    st.markdown('<p class="sub-header">🤖 AI Insights</p>', unsafe_allow_html=True)
    st.markdown(f'<div class="insight-box">{st.session_state.ai_insights}</div>', unsafe_allow_html=True)

# ============= INSTRUCTIONS =============
with st.expander("📋 Petunjuk Tugas"):
    st.markdown("""
    ### Langkah-langkah menyelesaikan tugas:
    
    1. **Identifikasi pabrik terburuk** - Lihat chart pertama, bar tertinggi adalah pabrik dengan kerusakan terbanyak
    2. **Klik atau pilih pabrik tersebut** dari dropdown
    3. **Lihat chart kedua** untuk melihat mesin paling bermasalah di pabrik itu
    4. **Ambil screenshot** seluruh dashboard
    5. **Unggah screenshot** sebagai jawaban tugas
    
    ### Jawaban untuk tugas:
    - **Pabrik dengan kerusakan tertinggi**: [Akan muncul setelah Anda memilih]
    - **Mesin paling bermasalah**: [Akan muncul di chart kedua]
    """)

# Footer
st.markdown("---")
st.markdown("© 2024 Deloitte Data Analytics | Port: 8502 (terpisah dari project lain)")