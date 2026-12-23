# AI Research Agent

A single CrewAI agent that searches with DuckDuckGo and writes a report using Groq (`openai/gpt-oss-120b`).

## Deploy on Streamlit Community Cloud
1. Push these files to a GitHub repository.
2. On share.streamlit.io, create an app with `app.py` as the main file.
3. In Advanced settings, choose Python 3.12 and add the secret `GROQ_API_KEY = "your-key"`.
