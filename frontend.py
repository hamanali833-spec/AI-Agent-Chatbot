# ---------- Step 1: Setup UI with Streamlit ----------
import streamlit as st

st.set_page_config(page_title="LangGraph Agent UI", layout="centered")
st.title("AI Chatbot Agents")
st.write("Create and interact with AI agents!")

system_prompt = st.text_area(
    "Define your AI agent:",
    height=70,
    placeholder="Type your system prompt here...",
    value="Act as an AI chatbot who is smart and friendly.",
)

MODEL_NAMES = ["openai/gpt-oss-120b", "openai/gpt-oss-20b",
               "llama-3.3-70b-versatile", "llama-3.1-8b-instant"]
selected_model = st.selectbox("Select model:", MODEL_NAMES)

allow_web_search = st.checkbox("Allow web search")

user_query = st.text_area("Enter your query:", height=150, placeholder="Ask anything!")


# ---------- Step 2: Connect with backend via URL ----------
import requests

API_URL = "http://127.0.0.1:9999/chat"

if st.button("Ask agent!"):
    if not user_query.strip():
        st.warning("Please enter a query first.")
    else:
        payload = {
            "model_name": selected_model,
            "system_prompt": system_prompt,
            "messages": [user_query],
            "allow_search": allow_web_search,
        }
        with st.spinner("Agent is thinking..."):
            try:
                response = requests.post(API_URL, json=payload, timeout=120)
                data = response.json()
                if "error" in data:
                    st.error(data["error"])
                else:
                    st.subheader("Agent response")
                    st.markdown(data["response"])
            except requests.exceptions.ConnectionError:
                st.error("Backend is not running. Start it with: python backend.py")