import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Manual Input - PredMaint AI",
    page_icon="📊",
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
        <h1 class="main-title">📊 Manual Input Prediction</h1>
        <p class="main-subtitle">Single Motor Health Analysis</p>
    </div>
""", unsafe_allow_html=True)

# Navigation
col1, col2, col3 = st.columns([1, 3, 1])
with col1:
    if st.button("← Back to Home", use_container_width=True):
        st.switch_page("pages/1_Home.py")

st.markdown("<br>", unsafe_allow_html=True)

# Instructions
st.markdown("""
    <div class="info-box">
        <p style="margin: 0; font-weight: 700;">📋 Instructions</p>
        <p style="margin: 0.5rem 0 0 0; font-size: 0.95rem;">
            Adjust the motor parameters below using the sliders. Click "Predict" to see the demo health status.
            <strong>Note:</strong> This is a UI preview - no actual ML prediction is running.
        </p>
    </div>
""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ====================================================
# INPUT SECTION
# ====================================================

st.markdown("### 📝 Motor Parameters")
st.markdown("<br>", unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    st.markdown('<div class="input-section">', unsafe_allow_html=True)
    st.markdown("#### 🌡️ Temperature Readings")
    
    air_temp = st.slider(
        "Air Temperature (Normalized)",
        min_value=0.0,
        max_value=1.0,
        value=0.5,
        step=0.01,
        help="Ambient air temperature around the motor"
    )
    
    process_temp = st.slider(
        "Process Temperature (Normalized)",
        min_value=0.0,
        max_value=1.0,
        value=0.5,
        step=0.01,
        help="Internal process temperature"
    )
    
    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    st.markdown('<div class="input-section">', unsafe_allow_html=True)
    st.markdown("#### ⚙️ Mechanical Parameters")
    
    rpm = st.slider(
        "Rotational Speed (RPM Normalized)",
        min_value=0.0,
        max_value=1.0,
        value=0.5,
        step=0.01,
        help="Motor rotation speed"
    )
    
    torque = st.slider(
        "Torque (Normalized)",
        min_value=0.0,
        max_value=1.0,
        value=0.5,
        step=0.01,
        help="Torque load on the motor"
    )
    
    st.markdown('</div>', unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

col1, col2, col3 = st.columns([1.5, 1, 1.5])
with col2:
    st.markdown('<div class="input-section">', unsafe_allow_html=True)
    st.markdown("#### 🔩 Wear Indicator")
    
    tool_wear = st.slider(
        "Tool Wear (Normalized)",
        min_value=0.0,
        max_value=1.0,
        value=0.3,
        step=0.01,
        help="Cumulative tool wear indicator"
    )
    
    st.markdown('</div>', unsafe_allow_html=True)

st.markdown("<br><br>", unsafe_allow_html=True)

# Predict Button
col1, col2, col3 = st.columns([1, 1, 1])
with col2:
    predict_btn = st.button("🔮 Predict Motor Health", use_container_width=True, type="primary")

st.markdown("<br>", unsafe_allow_html=True)

# ====================================================
# DEMO PREDICTION RESULTS
# ====================================================

if predict_btn or 'show_prediction' in st.session_state:
    st.session_state.show_prediction = True
    
    st.markdown("---")
    st.markdown("### 📊 Prediction Results")
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Simple demo logic - no ML, no random library needed
    risk_score = (air_temp + process_temp + torque + tool_wear - rpm * 0.3) / 4
    
    if risk_score < 0.35:
        status = "NORMAL"
        status_class = "status-normal"
        icon = "✅"
        message = "Motor operating within normal parameters"
        confidence = 94
        temp_status = "🟢 Normal"
        load_status = "🟢 Normal"
        wear_status = "🟢 Good"
    elif risk_score < 0.65:
        status = "WARNING"
        status_class = "status-warning"
        icon = "⚠️"
        message = "Potential issues detected - schedule maintenance soon"
        confidence = 88
        temp_status = "🟡 Monitor" if (air_temp + process_temp) / 2 > 0.6 else "🟢 Normal"
        load_status = "🟡 Elevated" if torque > 0.65 else "🟢 Normal"
        wear_status = "🟡 Monitor" if tool_wear > 0.5 else "🟢 Good"
    else:
        status = "CRITICAL"
        status_class = "status-critical"
        icon = "🚨"
        message = "High failure risk - immediate attention required!"
        confidence = 92
        temp_status = "🔴 High"
        load_status = "🔴 Critical"
        wear_status = "🔴 Replace"
    
    # Display Results
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.markdown(f"""
            <div class="result-card" style="text-align: center;">
                <h2 style="margin: 0 0 1.5rem 0; color: #1f2937;">Prediction Status</h2>
                <div class="status-badge {status_class}">
                    {icon} {status}
                </div>
                <p style="margin: 1.5rem 0 0.75rem 0; font-size: 1.15rem; color: #374151;">
                    {message}
                </p>
                <p style="margin: 0; font-size: 1rem; color: #6b7280;">
                    Confidence: <strong style="font-size: 1.2rem; color: #1f2937;">{confidence}%</strong>
                </p>
            </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Detailed Metrics
    st.markdown("#### 📈 Detailed Analysis")
    st.markdown("<br>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown(f"""
            <div class="metric-card">
                <p class="metric-label">Temperature Status</p>
                <p class="metric-value" style="font-size: 1.8rem;">
                    {temp_status}
                </p>
                <p style="margin: 0.5rem 0 0 0; font-size: 0.9rem; color: #6b7280;">
                    Avg: {((air_temp + process_temp) / 2):.2f}
                </p>
            </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
            <div class="metric-card">
                <p class="metric-label">Mechanical Load</p>
                <p class="metric-value" style="font-size: 1.8rem;">
                    {load_status}
                </p>
                <p style="margin: 0.5rem 0 0 0; font-size: 0.9rem; color: #6b7280;">
                    Torque: {torque:.2f}
                </p>
            </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown(f"""
            <div class="metric-card">
                <p class="metric-label">Wear Level</p>
                <p class="metric-value" style="font-size: 1.8rem;">
                    {wear_status}
                </p>
                <p style="margin: 0.5rem 0 0 0; font-size: 0.9rem; color: #6b7280;">
                    Index: {tool_wear:.2f}
                </p>
            </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Parameter Summary
    st.markdown("#### 📋 Input Summary")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown(f"""
            <div class="info-box">
                <p style="margin: 0; font-weight: 700;">Temperature Parameters</p>
                <ul style="margin: 0.5rem 0 0 1.5rem; font-size: 0.9rem;">
                    <li>Air Temperature: <strong>{air_temp:.2f}</strong></li>
                    <li>Process Temperature: <strong>{process_temp:.2f}</strong></li>
                </ul>
            </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
            <div class="info-box">
                <p style="margin: 0; font-weight: 700;">Mechanical Parameters</p>
                <ul style="margin: 0.5rem 0 0 1.5rem; font-size: 0.9rem;">
                    <li>Rotational Speed: <strong>{rpm:.2f}</strong></li>
                    <li>Torque: <strong>{torque:.2f}</strong></li>
                    <li>Tool Wear: <strong>{tool_wear:.2f}</strong></li>
                </ul>
            </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Demo Note
    st.markdown("""
        <div class="info-box info-box-warning">
            <p style="margin: 0; font-weight: 700;">ℹ️ Demo Mode</p>
            <p style="margin: 0.5rem 0 0 0; font-size: 0.9rem;">
                This is a UI demonstration only. Results are simulated based on input values.
                No actual machine learning model is running.
            </p>
        </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ====================================================
# FOOTER
# ====================================================

st.markdown("---")
st.markdown("""
    <div style="text-align: center; color: #6b7280;">
        <p style="margin: 0; font-size: 0.9rem;">
            Manual Input Module | PredMaint AI UI Demo
        </p>
    </div>
""", unsafe_allow_html=True)
