import streamlit as st

# Page configuration
st.set_page_config(
    page_title="PredMaint AI - Home",
    page_icon="🔧",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Load custom CSS
def load_css():
    try:
        with open("static/style.css") as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
    except:
        pass

load_css()

# ====================================================
# HEADER
# ====================================================

st.markdown("""
    <div class="main-header">
        <h1 class="main-title">🔧 PredMaint AI</h1>
        <p class="main-subtitle">Motor Health Monitoring & Predictive Maintenance</p>
        <p style="font-size: 0.95rem; opacity: 0.9; margin-top: 0.75rem;">
            AI-Powered Equipment Failure Prediction System | UI Demo Version
        </p>
    </div>
""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ====================================================
# FEATURE CARDS
# ====================================================

st.markdown("### 🎯 Explore Features")
st.markdown("<br>", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
        <div class="feature-card">
            <span class="feature-icon">📊</span>
            <h3 class="feature-title">Manual Input Prediction</h3>
            <p class="feature-description">
                Analyze individual motor health by entering sensor parameters.
                Get instant AI-powered predictions with confidence scores.
            </p>
        </div>
    """, unsafe_allow_html=True)
    
    if st.button("🚀 Launch Manual Input", key="btn_manual", use_container_width=True):
        st.switch_page("pages/2_Manual_Input.py")

with col2:
    st.markdown("""
        <div class="feature-card">
            <span class="feature-icon">📁</span>
            <h3 class="feature-title">Batch Processing</h3>
            <p class="feature-description">
                Upload CSV files to analyze multiple motors at once.
                Process hundreds of records with detailed reports.
            </p>
        </div>
    """, unsafe_allow_html=True)
    
    if st.button("🚀 Launch Batch Processing", key="btn_batch", use_container_width=True):
        st.switch_page("pages/3_Batch_Input.py")

with col3:
    st.markdown("""
        <div class="feature-card">
            <span class="feature-icon">⚙️</span>
            <h3 class="feature-title">Realtime Simulator</h3>
            <p class="feature-description">
                Interactive virtual motor with live animations.
                Real-time monitoring with dynamic parameter adjustments.
            </p>
        </div>
    """, unsafe_allow_html=True)
    
    if st.button("🚀 Launch Simulator", key="btn_simulator", use_container_width=True):
        st.switch_page("pages/4_Realtime_Simulator.py")

st.markdown("<br><br>", unsafe_allow_html=True)

# ====================================================
# SYSTEM OVERVIEW
# ====================================================

st.markdown("---")
st.markdown("### 📈 System Capabilities")
st.markdown("<br>", unsafe_allow_html=True)

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown("""
        <div class="metric-card">
            <p class="metric-label">Prediction Accuracy</p>
            <p class="metric-value">95%+</p>
        </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
        <div class="metric-card">
            <p class="metric-label">Input Methods</p>
            <p class="metric-value">3</p>
        </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
        <div class="metric-card">
            <p class="metric-label">ML Algorithm</p>
            <p class="metric-value" style="font-size: 1.6rem;">Random Forest</p>
        </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown("""
        <div class="metric-card">
            <p class="metric-label">Response Time</p>
            <p class="metric-value" style="font-size: 2rem;">&lt;100ms</p>
        </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ====================================================
# KEY FEATURES
# ====================================================

st.markdown("---")
st.markdown("### ✨ Key Features")
st.markdown("<br>", unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
        <div class="info-box info-box-success">
            <p style="margin: 0; font-weight: 700; font-size: 1.1rem;">🎯 Smart Prediction Engine</p>
            <ul style="margin: 0.75rem 0 0 1.5rem; font-size: 0.95rem;">
                <li>AI-powered failure prediction</li>
                <li>Multi-parameter analysis</li>
                <li>Real-time risk assessment</li>
                <li>Confidence scoring</li>
            </ul>
        </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
        <div class="info-box">
            <p style="margin: 0; font-weight: 700; font-size: 1.1rem;">🔧 Advanced Monitoring</p>
            <ul style="margin: 0.75rem 0 0 1.5rem; font-size: 0.95rem;">
                <li>Temperature tracking</li>
                <li>Speed & torque analysis</li>
                <li>Tool wear detection</li>
                <li>Live sensor readings</li>
            </ul>
        </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
        <div class="info-box info-box-warning">
            <p style="margin: 0; font-weight: 700; font-size: 1.1rem;">🚨 Safety Alerts</p>
            <ul style="margin: 0.75rem 0 0 1.5rem; font-size: 0.95rem;">
                <li>Automated alert system</li>
                <li>Buzzer notifications</li>
                <li>Emergency shutdown</li>
                <li>Critical status warnings</li>
            </ul>
        </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
        <div class="info-box">
            <p style="margin: 0; font-weight: 700; font-size: 1.1rem;">📊 Multiple Input Options</p>
            <ul style="margin: 0.75rem 0 0 1.5rem; font-size: 0.95rem;">
                <li>Manual single-motor entry</li>
                <li>Bulk CSV processing</li>
                <li>Real-time simulation</li>
                <li>Downloadable reports</li>
            </ul>
        </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ====================================================
# FOOTER
# ====================================================

st.markdown("---")
st.markdown("""
    <div style="text-align: center; color: #6b7280; padding: 1.5rem;">
        <p style="margin: 0; font-size: 1rem; font-weight: 600;">
            🔧 <strong>PredMaint AI</strong> - Predictive Maintenance System
        </p>
        <p style="margin: 0.75rem 0 0 0; font-size: 0.9rem;">
            Built with Streamlit | UI Demo Version for Review
        </p>
    </div>
""", unsafe_allow_html=True)
