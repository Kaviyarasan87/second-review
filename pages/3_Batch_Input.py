import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Batch Processing - PredMaint AI",
    page_icon="📁",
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
        <h1 class="main-title">📁 Batch Processing</h1>
        <p class="main-subtitle">Bulk Motor Analysis via CSV Upload</p>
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
            Upload a CSV file containing motor sensor data or click "Process Batch" to see demo results.
            <strong>Note:</strong> This is a UI preview - no actual file processing is running.
        </p>
    </div>
""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ====================================================
# UPLOAD SECTION
# ====================================================

st.markdown("### 📤 Upload CSV File")
st.markdown("<br>", unsafe_allow_html=True)

col1, col2, col3 = st.columns([1, 2, 1])

with col2:
    st.markdown("""
        <div class="upload-box">
            <p style="font-size: 4rem; margin: 0;">📁</p>
            <p style="font-size: 1.3rem; font-weight: 700; margin: 1rem 0 0.5rem 0; color: #1f2937;">
                Drop your CSV file here
            </p>
            <p style="font-size: 0.95rem; color: #6b7280; margin: 0;">
                Supported format: CSV with motor sensor data
            </p>
        </div>
    """, unsafe_allow_html=True)
    
    uploaded_file = st.file_uploader(
        "Choose a CSV file",
        type=['csv'],
        label_visibility="collapsed"
    )

st.markdown("<br>", unsafe_allow_html=True)

# Process Button
col1, col2, col3 = st.columns([1, 1, 1])
with col2:
    process_btn = st.button("⚡ Process Batch", use_container_width=True, type="primary")

st.markdown("<br>", unsafe_allow_html=True)

# ====================================================
# DEMO RESULTS
# ====================================================

if process_btn or 'show_batch_results' in st.session_state:
    st.session_state.show_batch_results = True
    
    st.markdown("---")
    st.markdown("### 📊 Processing Results")
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Demo counts - no random library needed
    total_records = 127
    normal_count = 89
    warning_count = 26
    critical_count = 12
    
    # System Overview
    st.markdown("#### 📈 System Overview")
    st.markdown("<br>", unsafe_allow_html=True)
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown(f"""
            <div class="metric-card">
                <p class="metric-label">Total Records</p>
                <p class="metric-value">{total_records}</p>
            </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
            <div class="metric-card" style="border-left-color: #10b981;">
                <p class="metric-label">Normal</p>
                <p class="metric-value" style="color: #10b981;">{normal_count}</p>
                <p style="margin: 0; font-size: 0.9rem; color: #6b7280;">
                    {(normal_count/total_records*100):.1f}%
                </p>
            </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown(f"""
            <div class="metric-card" style="border-left-color: #f59e0b;">
                <p class="metric-label">Warning</p>
                <p class="metric-value" style="color: #f59e0b;">{warning_count}</p>
                <p style="margin: 0; font-size: 0.9rem; color: #6b7280;">
                    {(warning_count/total_records*100):.1f}%
                </p>
            </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown(f"""
            <div class="metric-card" style="border-left-color: #ef4444;">
                <p class="metric-label">Critical</p>
                <p class="metric-value" style="color: #ef4444;">{critical_count}</p>
                <p style="margin: 0; font-size: 0.9rem; color: #6b7280;">
                    {(critical_count/total_records*100):.1f}%
                </p>
            </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<br><br>", unsafe_allow_html=True)
    
    # Sample Results Table (HTML only - no pandas)
    st.markdown("#### 📋 Sample Results Preview")
    st.markdown("<br>", unsafe_allow_html=True)
    
    st.markdown("""
        <div style="background: white; border-radius: 12px; padding: 1.5rem; box-shadow: 0 4px 12px rgba(0,0,0,0.08);">
            <table style="width: 100%; border-collapse: collapse;">
                <thead>
                    <tr style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white;">
                        <th style="padding: 1rem; text-align: left; border-radius: 8px 0 0 0;">Machine ID</th>
                        <th style="padding: 1rem; text-align: center;">Air Temp</th>
                        <th style="padding: 1rem; text-align: center;">Process Temp</th>
                        <th style="padding: 1rem; text-align: center;">RPM</th>
                        <th style="padding: 1rem; text-align: center;">Torque</th>
                        <th style="padding: 1rem; text-align: center;">Wear</th>
                        <th style="padding: 1rem; text-align: center;">Prediction</th>
                        <th style="padding: 1rem; text-align: center; border-radius: 0 8px 0 0;">Confidence</th>
                    </tr>
                </thead>
                <tbody>
                    <tr style="border-bottom: 1px solid #e5e7eb;">
                        <td style="padding: 0.75rem; font-weight: 600;">M001</td>
                        <td style="padding: 0.75rem; text-align: center;">0.52</td>
                        <td style="padding: 0.75rem; text-align: center;">0.61</td>
                        <td style="padding: 0.75rem; text-align: center;">0.73</td>
                        <td style="padding: 0.75rem; text-align: center;">0.48</td>
                        <td style="padding: 0.75rem; text-align: center;">0.25</td>
                        <td style="padding: 0.75rem; text-align: center;">✅ Normal</td>
                        <td style="padding: 0.75rem; text-align: center; font-weight: 600;">95%</td>
                    </tr>
                    <tr style="border-bottom: 1px solid #e5e7eb; background: #f9fafb;">
                        <td style="padding: 0.75rem; font-weight: 600;">M002</td>
                        <td style="padding: 0.75rem; text-align: center;">0.68</td>
                        <td style="padding: 0.75rem; text-align: center;">0.72</td>
                        <td style="padding: 0.75rem; text-align: center;">0.65</td>
                        <td style="padding: 0.75rem; text-align: center;">0.62</td>
                        <td style="padding: 0.75rem; text-align: center;">0.41</td>
                        <td style="padding: 0.75rem; text-align: center;">⚠️ Warning</td>
                        <td style="padding: 0.75rem; text-align: center; font-weight: 600;">88%</td>
                    </tr>
                    <tr style="border-bottom: 1px solid #e5e7eb;">
                        <td style="padding: 0.75rem; font-weight: 600;">M003</td>
                        <td style="padding: 0.75rem; text-align: center;">0.45</td>
                        <td style="padding: 0.75rem; text-align: center;">0.53</td>
                        <td style="padding: 0.75rem; text-align: center;">0.81</td>
                        <td style="padding: 0.75rem; text-align: center;">0.39</td>
                        <td style="padding: 0.75rem; text-align: center;">0.18</td>
                        <td style="padding: 0.75rem; text-align: center;">✅ Normal</td>
                        <td style="padding: 0.75rem; text-align: center; font-weight: 600;">96%</td>
                    </tr>
                    <tr style="border-bottom: 1px solid #e5e7eb; background: #f9fafb;">
                        <td style="padding: 0.75rem; font-weight: 600;">M004</td>
                        <td style="padding: 0.75rem; text-align: center;">0.78</td>
                        <td style="padding: 0.75rem; text-align: center;">0.85</td>
                        <td style="padding: 0.75rem; text-align: center;">0.55</td>
                        <td style="padding: 0.75rem; text-align: center;">0.74</td>
                        <td style="padding: 0.75rem; text-align: center;">0.68</td>
                        <td style="padding: 0.75rem; text-align: center;">🚨 Critical</td>
                        <td style="padding: 0.75rem; text-align: center; font-weight: 600;">91%</td>
                    </tr>
                    <tr style="border-bottom: 1px solid #e5e7eb;">
                        <td style="padding: 0.75rem; font-weight: 600;">M005</td>
                        <td style="padding: 0.75rem; text-align: center;">0.58</td>
                        <td style="padding: 0.75rem; text-align: center;">0.63</td>
                        <td style="padding: 0.75rem; text-align: center;">0.70</td>
                        <td style="padding: 0.75rem; text-align: center;">0.55</td>
                        <td style="padding: 0.75rem; text-align: center;">0.32</td>
                        <td style="padding: 0.75rem; text-align: center;">✅ Normal</td>
                        <td style="padding: 0.75rem; text-align: center; font-weight: 600;">94%</td>
                    </tr>
                    <tr style="background: #f9fafb;">
                        <td colspan="8" style="padding: 1rem; text-align: center; color: #6b7280; font-style: italic;">
                            ... and {total_records - 5} more records
                        </td>
                    </tr>
                </tbody>
            </table>
        </div>
    """, unsafe_allow_html=True)
    
    st.markdown("<br><br>", unsafe_allow_html=True)
    
    # Download Section
    col1, col2, col3 = st.columns([1, 1, 1])
    with col2:
        st.markdown("""
            <div class="info-box info-box-success" style="text-align: center;">
                <p style="margin: 0; font-weight: 700; font-size: 1.1rem;">✅ Processing Complete</p>
                <p style="margin: 0.75rem 0 0 0; font-size: 0.9rem;">
                    Download button would appear here in the production version
                </p>
            </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Demo Note
    st.markdown("""
        <div class="info-box info-box-warning">
            <p style="margin: 0; font-weight: 700;">ℹ️ Demo Mode</p>
            <p style="margin: 0.5rem 0 0 0; font-size: 0.9rem;">
                This is a UI demonstration only. File processing is simulated with sample data.
                No actual CSV processing or machine learning predictions are running.
            </p>
        </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ====================================================
# CSV FORMAT DOCUMENTATION
# ====================================================

with st.expander("📝 View Expected CSV Format"):
    st.markdown("""
    ### CSV Structure
    
    Your CSV file should contain the following columns:
    
    ```
    machine_id,air_temp,process_temp,rotational_speed,torque,tool_wear
    M001,0.52,0.61,0.73,0.48,0.25
    M002,0.68,0.72,0.65,0.62,0.41
    M003,0.45,0.53,0.81,0.39,0.18
    ```
    
    ### Column Descriptions
    
    - **machine_id**: Unique identifier for each motor
    - **air_temp**: Normalized air temperature (0.0 to 1.0)
    - **process_temp**: Normalized process temperature (0.0 to 1.0)
    - **rotational_speed**: Normalized RPM value (0.0 to 1.0)
    - **torque**: Normalized torque measurement (0.0 to 1.0)
    - **tool_wear**: Normalized wear indicator (0.0 to 1.0)
    
    ### Requirements
    
    - All columns must be present
    - Values should be normalized between 0 and 1
    - File encoding: UTF-8
    - No missing values
    """)

st.markdown("<br><br>", unsafe_allow_html=True)

# ====================================================
# FOOTER
# ====================================================

st.markdown("---")
st.markdown("""
    <div style="text-align: center; color: #6b7280;">
        <p style="margin: 0; font-size: 0.9rem;">
            Batch Processing Module | PredMaint AI UI Demo
        </p>
    </div>
""", unsafe_allow_html=True)
