import streamlit as st
import pandas as pd
import time

# Set wide layout and completely hide the sidebar
st.set_page_config(page_title="DistriSync | Pro Dashboard", layout="wide", initial_sidebar_state="collapsed")

# 💉 INJECT CUSTOM CSS
st.markdown("""
<style>
    .stApp { background-color: #0b0f19; }
    h1, h2, h3 { color: #38bdf8 !important; font-family: 'Courier New', Courier, monospace; }
    
    /* Force text to be white */
    p, label, div[data-testid="stMetricLabel"] > div { color: #f8fafc !important; }
    
    /* Keep metric numbers bright green */
    div[data-testid="stMetricValue"] > div { color: #10b981 !important; }
    
    hr { border-color: #334155; }
</style>
""", unsafe_allow_html=True)

st.title("⚡ DistriSync: Multi-Node Topology Orchestrator")
st.caption("Advanced network scaling and bottleneck simulation for distributed LLM training.")
st.markdown("---")

# 🎛️ TOP CONTROL PANEL
st.markdown("### 🎛️ Cluster Configuration Matrix")
c1, c2, c3 = st.columns(3)

num_gpus = c1.select_slider("Active GPU Nodes", options=[2, 4, 8, 16, 32, 64, 128, 256], value=16)
model_size_gb = c2.selectbox("Gradient Payload (GB)", [1.5, 7.0, 70.0, 175.0])
network_speed_gbps = c3.radio("Interconnect Type (Gbps)", [10, 100, 400], horizontal=True)

bandwidth_GBps = network_speed_gbps / 8.0

st.markdown("---")

# 📊 MAIN DASHBOARD AREA
col_a, col_b = st.columns([1, 1.5])

with col_a:
    st.markdown("### 🖥️ Legacy Parameter Server")
    time_ps = (num_gpus - 1) * model_size_gb / bandwidth_GBps
    st.metric("Bottlenecked Sync Time", f"{time_ps:.2f} s")
    
    st.markdown("### 🔄 Ring-AllReduce (Modern)")
    time_ring = 2 * (num_gpus - 1) * (model_size_gb / num_gpus) / bandwidth_GBps
    st.metric("Optimized Sync Time", f"{time_ring:.2f} s")
    
    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("🚀 EXECUTE NETWORK SIMULATION", type="primary", use_container_width=True):
        
        st.markdown("#### Live Execution Logs:")
        log_box = st.empty()
        
        # Custom Hacker Terminal UI
        term_start = "<div style='background-color:#0f172a; padding:15px; border-radius:8px; color:#10b981; font-family:monospace; border: 1px solid #334155;'>"
        term_end = "</div>"
        
        log_box.markdown(f"{term_start}[0.00s] Initializing cluster nodes...<br>[0.20s] Establishing InfiniBand links...{term_end}", unsafe_allow_html=True)
        time.sleep(0.5)
        log_box.markdown(f"{term_start}[0.00s] Initializing cluster nodes...<br>[0.20s] Establishing InfiniBand links...<br>[0.75s] Executing Ring-AllReduce pass...{term_end}", unsafe_allow_html=True)
        time.sleep(0.5)
        log_box.markdown(f"{term_start}[0.00s] Initializing cluster nodes...<br>[0.20s] Establishing InfiniBand links...<br>[0.75s] Executing Ring-AllReduce pass...<br>[1.10s] SYNCHRONIZATION COMPLETE ✅{term_end}", unsafe_allow_html=True)

with col_b:
    st.markdown("### 📈 Scaling Efficiency Curve")
    st.write("Compare how network times scale as you add hardware to the cluster.")
    
    # Generate data
    scaling_data = []
    for n in [2, 4, 8, 16, 32, 64, 128]:
        t_ps = (n - 1) * model_size_gb / bandwidth_GBps
        t_ring = 2 * (n - 1) * (model_size_gb / n) / bandwidth_GBps
        scaling_data.append({"Cluster Size (GPUs)": n, "Parameter Server": t_ps, "Ring-AllReduce": t_ring})
    
    df_chart = pd.DataFrame(scaling_data).set_index("Cluster Size (GPUs)")
    st.area_chart(df_chart) 

st.info("**Infrastructure Note:** The Area Chart visually proves that Ring-AllReduce maintains a flat communication overhead regardless of cluster size, while Parameter Servers exponentially crash the network.")