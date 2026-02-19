import streamlit as st
from streamlit_autorefresh import st_autorefresh
from sense_backend import run_sense_engine

st.set_page_config(
    page_title="S.E.N.S.E Control Room",
    layout="wide"
)

st_autorefresh(interval=3000, key="sense_refresh")

st.markdown("""
<style>
body {
    background-color: #0e1117;
    color: #e6e6e6;
}
[data-testid="metric-container"] {
    background-color: #1c1f26;
    border-radius: 10px;
    padding: 15px;
}
</style>
""", unsafe_allow_html=True)

st.title("S.E.N.S.E – Industrial Control Dashboard")
st.caption("Smart Equipment Networking & Surveillance Engine")

data = run_sense_engine("conveyor_raw_data.csv")
latest = data.iloc[-1]

col1, col2, col3 = st.columns(3)

col1.metric("Health Score", f"{latest['health_score']} / 100")
col2.metric("Machine Status", latest["status"])
col3.metric("Load (%)", f"{latest['load_percent']}")

st.subheader("System Alert")
if latest["status"] == "Healthy":
    st.success(latest["alert"])
elif latest["status"] == "Warning":
    st.warning(latest["alert"])
else:
    st.error(latest["alert"])

st.subheader("Live Sensor Trends")
st.line_chart(
    data.set_index("timestamp")[["vibration_mm_s", "temperature_c"]]
)

with st.expander("View Processed Data (Engineer Mode)"):
    st.dataframe(data)
