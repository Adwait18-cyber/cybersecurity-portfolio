"""Optional Streamlit dashboard for the synthetic CyberSentinel dataset."""
from pathlib import Path
import streamlit as st
from src.cybersentinel import load_events, detect_repeated_failures

st.set_page_config(page_title="CyberSentinel", page_icon="🛡️")
st.title("CyberSentinel — Security Log Learning Dashboard")
st.caption("Educational demonstration using synthetic sample logs only.")
threshold = st.slider("Alert threshold", min_value=1, max_value=10, value=3)
sample = Path("data/sample_auth.log")
events, malformed = load_events(sample)
alerts = detect_repeated_failures(events, threshold)
col1, col2, col3 = st.columns(3)
col1.metric("Valid events", len(events))
col2.metric("Malformed lines", malformed)
col3.metric("Patterns flagged", len(alerts))
st.subheader("Repeated failed-login patterns")
if alerts:
    st.dataframe(alerts, use_container_width=True)
else:
    st.success("No patterns meet the selected threshold.")
st.info("A real monitoring system needs time windows, secure log handling, validation, and human review.")
