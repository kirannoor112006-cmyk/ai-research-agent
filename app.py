"""Streamlit web page for the research agent."""
import streamlit as st

from agent import run_research

st.set_page_config(page_title="AI Research Agent", page_icon="🔎")
st.title("🔎 AI Research Agent")
st.write("Enter a topic and get a short research report.")

try:
    api_key = st.secrets["GROQ_API_KEY"]
except (KeyError, FileNotFoundError):
    st.error('Add GROQ_API_KEY = "your-key" in your app’s Settings → Secrets.')
    st.stop()

topic = st.text_input("Research topic", placeholder="e.g. Solar energy in Pakistan")

if st.button("Write report", type="primary"):
    if not topic.strip():
        st.warning("Please enter a topic first.")
    else:
        st.session_state.pop("report", None)
        try:
            with st.spinner("Searching and writing... this can take a minute or two."):
                st.session_state["report"] = run_research(topic.strip(), api_key)
        except Exception as error:
            st.error(f"Could not create the report: {error}")

if "report" in st.session_state:
    st.markdown(st.session_state["report"])
    st.download_button("Download report", st.session_state["report"], file_name="report.md")
