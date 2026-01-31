import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Realtime Simulator - PredMaint AI",
    page_icon="⚙️",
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
        <h1 class="main-title">⚙️ Realtime Motor Simulator</h1>
        <p class="main-subtitle">Interactive Virtual Motor with Live Monitoring</p>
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
            Adjust motor parameters using the sliders. Watch the animation speed change and status update.
            <strong>Note:</strong> This is a UI preview - no backend logic is running.
        </p>
    </div>
""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# Initialize session state
if 'rpm_value' not in st.session_state:
    st.session_state.rpm_value = 50
if 'load_value' not in st.session_state:
    st.session_state.load_value = 50

# ====================================================
# MAIN LAYOUT - MOTOR DISPLAY & CONTROLS
# ====================================================

col1, col2 = st.columns([1, 1])

with col1:
    st.markdown("### 🎬 Virtual Motor")
    
    # Determine animation speed
    rpm = st.session_state.rpm_value
    if rpm < 30:
        speed_class = "motor-slow"
        speed_text = "Low Speed"
    elif rpm < 70:
        speed_class = "motor-medium"
        speed_text = "Medium Speed"
    else:
        speed_class = "motor-fast"
        speed_text = "High Speed"
    
    # Motor Animation
    st.markdown(f"""
        <div class="motor-container">
            <div class="motor-icon {speed_class}">⚙️</div>
            <p style="color: white; font-size: 1.4rem; font-weight: 700; margin: 1.5rem 0 0 0;">
                {speed_text}
            </p>
            <p style="color: rgba(255,255,255,0.9); font-size: 1.1rem; margin: 0.5rem 0 0 0;">
                {rpm} RPM | Load: {st.session_state.load_value}%
            </p>
        </div>
    """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Status Display
    load = st.session_state.load_value
    risk_score = (load - rpm * 0.3) / 100
    
    if risk_score < 0.2:
        status = "NORMAL"
        status_class = "status-normal"
        icon = "✅"
        message = "Motor operating normally"
    elif risk_score < 0.5:
        status = "WARNING"
        status_class = "status-warning"
        icon = "⚠️"
        message = "Monitor motor parameters"
    else:
        status = "CRITICAL"
        status_class = "status-critical"
        icon = "🚨"
        message = "High load detected!"
    
    st.markdown(f"""
        <div class="result-card" style="text-align: center;">
            <h3 style="margin: 0 0 1rem 0; color: #1f2937;">Current Status</h3>
            <div class="status-badge {status_class}">
                {icon} {status}
            </div>
            <p style="margin: 1rem 0 0 0; font-size: 1.05rem; color: #374151;">
                {message}
            </p>
        </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("### 🎛️ Control Panel")
    
    st.markdown('<div class="input-section">', unsafe_allow_html=True)
    
    # RPM Control
    st.markdown("#### ⚡ Motor Speed Control")
    rpm_slider = st.slider(
        "RPM (Rotations Per Minute)",
        min_value=0,
        max_value=100,
        value=st.session_state.rpm_value,
        step=5,
        key="rpm_control",
        help="Adjust motor rotation speed"
    )
    st.session_state.rpm_value = rpm_slider
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Load Control
    st.markdown("#### 🔧 Load Control")
    load_slider = st.slider(
        "Load Level (%)",
        min_value=0,
        max_value=100,
        value=st.session_state.load_value,
        step=5,
        key="load_control",
        help="Adjust motor load level"
    )
    st.session_state.load_value = load_slider
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Safety Settings
    st.markdown('<div class="input-section">', unsafe_allow_html=True)
    st.markdown("#### 🚨 Safety Settings")
    
    buzzer_enabled = st.checkbox(
        "✅ Enable Buzzer Alerts",
        value=True,
        help="Enable audio alerts for critical conditions (demo only)"
    )
    
    auto_shutdown = st.checkbox(
        "🛑 Auto Emergency Shutdown",
        value=True,
        help="Automatically shutdown on critical failure (demo only)"
    )
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Safety Status
    if buzzer_enabled or auto_shutdown:
        st.markdown(f"""
            <div class="info-box info-box-success">
                <p style="margin: 0; font-weight: 700;">✅ Safety Systems Active</p>
                <p style="margin: 0.5rem 0 0 0; font-size: 0.9rem;">
                    {'🔔 Buzzer Enabled | ' if buzzer_enabled else ''}
                    {'🛑 Auto Shutdown Enabled' if auto_shutdown else ''}
                </p>
            </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown("""
            <div class="info-box info-box-warning">
                <p style="margin: 0; font-weight: 700;">⚠️ Safety Systems Disabled</p>
                <p style="margin: 0.5rem 0 0 0; font-size: 0.9rem;">
                    No automated safety features are active
                </p>
            </div>
        """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ====================================================
# LIVE METRICS DASHBOARD
# ====================================================

st.markdown("---")
st.markdown("### 📊 Live Metrics Dashboard")
st.markdown("<br>", unsafe_allow_html=True)

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown(f"""
        <div class="metric-card">
            <p class="metric-label">Current RPM</p>
            <p class="metric-value" style="font-size: 2.5rem;">{rpm_slider}</p>
        </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
        <div class="metric-card">
            <p class="metric-label">Load Level</p>
            <p class="metric-value" style="font-size: 2.5rem;">{load_slider}%</p>
        </div>
    """, unsafe_allow_html=True)

with col3:
    temp = int(20 + (load_slider * 0.5) + (rpm_slider * 0.3))
    st.markdown(f"""
        <div class="metric-card">
            <p class="metric-label">Temperature</p>
            <p class="metric-value" style="font-size: 2.5rem;">{temp}°C</p>
        </div>
    """, unsafe_allow_html=True)

with col4:
    vibration = round((load_slider * 0.02) + (rpm_slider * 0.01), 2)
    st.markdown(f"""
        <div class="metric-card">
            <p class="metric-label">Vibration</p>
            <p class="metric-value" style="font-size: 2.5rem;">{vibration}g</p>
        </div>
    """, unsafe_allow_html=True)

st.markdown("<br><br>", unsafe_allow_html=True)

# ====================================================
# SENSOR READINGS
# ====================================================

st.markdown("#### 📡 Sensor Readings")
st.markdown("<br>", unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    air_temp_val = round(0.3 + (load_slider * 0.005), 2)
    process_temp_val = round(0.4 + (load_slider * 0.006), 2)
    rpm_val = round(rpm_slider / 100, 2)
    torque_val = round(0.3 + (load_slider * 0.007), 2)
    wear_val = round(0.2 + (load_slider * 0.002), 2)
    
    st.markdown(f"""
        <div class="info-box">
            <table style="width: 100%; font-size: 0.95rem;">
                <tr style="border-bottom: 1px solid #e5e7eb;">
                    <td style="padding: 0.5rem 0;"><strong>Sensor</strong></td>
                    <td style="padding: 0.5rem 0; text-align: center;"><strong>Value</strong></td>
                    <td style="padding: 0.5rem 0; text-align: right;"><strong>Status</strong></td>
                </tr>
                <tr style="border-bottom: 1px solid #e5e7eb;">
                    <td style="padding: 0.5rem 0;">Air Temperature</td>
                    <td style="padding: 0.5rem 0; text-align: center;">{air_temp_val}</td>
                    <td style="padding: 0.5rem 0; text-align: right;">{'🔴 High' if load_slider > 70 else '🟢 Normal'}</td>
                </tr>
                <tr style="border-bottom: 1px solid #e5e7eb;">
                    <td style="padding: 0.5rem 0;">Process Temperature</td>
                    <td style="padding: 0.5rem 0; text-align: center;">{process_temp_val}</td>
                    <td style="padding: 0.5rem 0; text-align: right;">{'🔴 High' if load_slider > 70 else '🟢 Normal'}</td>
                </tr>
                <tr style="border-bottom: 1px solid #e5e7eb;">
                    <td style="padding: 0.5rem 0;">Rotational Speed</td>
                    <td style="padding: 0.5rem 0; text-align: center;">{rpm_val}</td>
                    <td style="padding: 0.5rem 0; text-align: right;">{'⚠️ High' if rpm_slider > 80 else '🟢 Normal'}</td>
                </tr>
                <tr style="border-bottom: 1px solid #e5e7eb;">
                    <td style="padding: 0.5rem 0;">Torque</td>
                    <td style="padding: 0.5rem 0; text-align: center;">{torque_val}</td>
                    <td style="padding: 0.5rem 0; text-align: right;">{'⚠️ Warning' if load_slider > 75 else '🟢 Normal'}</td>
                </tr>
                <tr>
                    <td style="padding: 0.5rem 0;">Tool Wear</td>
                    <td style="padding: 0.5rem 0; text-align: center;">{wear_val}</td>
                    <td style="padding: 0.5rem 0; text-align: right;">{'⚠️ Monitor' if load_slider > 80 else '🟢 Good'}</td>
                </tr>
            </table>
        </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown('<div class="info-box info-box-warning">', unsafe_allow_html=True)
    st.markdown('<p style="margin: 0; font-weight: 700;">⚠️ Active Alerts</p>', unsafe_allow_html=True)
    
    alerts = []
    if load_slider > 80:
        alerts.append("🔴 High load detected - reduce load immediately")
    if rpm_slider > 85:
        alerts.append("🔴 Excessive RPM - risk of mechanical failure")
    if load_slider > 70 and rpm_slider < 40:
        alerts.append("⚠️ Low speed with high load - efficiency warning")
    if not alerts:
        alerts.append("🟢 All systems operating normally")
    
    st.markdown('<ul style="margin: 0.5rem 0 0 1.5rem; font-size: 0.9rem;">', unsafe_allow_html=True)
    for alert in alerts:
        st.markdown(f'<li>{alert}</li>', unsafe_allow_html=True)
    st.markdown('</ul></div>', unsafe_allow_html=True)

st.markdown("<br><br>", unsafe_allow_html=True)

# ====================================================
# REFRESH & DEMO NOTE
# ====================================================

col1, col2, col3 = st.columns([1, 1, 1])
with col2:
    if st.button("🔄 Refresh Simulation", use_container_width=True):
        st.rerun()

st.markdown("<br>", unsafe_allow_html=True)

st.markdown("""
    <div class="info-box info-box-warning">
        <p style="margin: 0; font-weight: 700;">ℹ️ Demo Mode</p>
        <p style="margin: 0.5rem 0 0 0; font-size: 0.9rem;">
            This is a UI demonstration only. Motor animation and sensor readings are simulated.
            No actual hardware connections or machine learning predictions are running.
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
            Realtime Simulator Module | PredMaint AI UI Demo
        </p>
    </div>
""", unsafe_allow_html=True)
