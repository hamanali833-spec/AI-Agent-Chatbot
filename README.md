# Agentic AI Chatbot

An AI agent chatbot that decides on its own when to search the web, built with LangChain, LangGraph, FastAPI and Streamlit.

## Features
- AI agent that uses Tavily web search for current information
- Choose between Groq models (GPT-OSS 120B/20B, Llama 3.3 70B, Llama 3.1 8B)
- Custom system prompt to define the agent's personality
- Toggle web search on or off

## Tech Stack
Python, LangChain, LangGraph, Groq API, Tavily, FastAPI, Pydantic, Streamlit, AI_Agents

## Architecture
Streamlit UI → FastAPI backend (/chat) → LangChain agent → Groq LLM + Tavily search

## Setup
1. Clone the repo and create a virtual environment
2. Install dependencies: `pip install -r requirements.txt`
3. Create a `.env` file:
   ```
   GROQ_API_KEY=your_groq_key
   TAVILY_API_KEY=your_tavily_key
   ```
4. Run the backend: `python backend.py`
5. In a second terminal, run the frontend: `streamlit run frontend.py`