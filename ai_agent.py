#setup api key for groq and tavily
import os
from dotenv import load_dotenv
from datetime import date

load_dotenv(override=True)
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")

#setup tools  & llms  

from langchain_groq import ChatGroq
from langchain_tavily import TavilySearch

groq_llm = ChatGroq(model = "llama-3.3-70b-versatile")
groq_llm = ChatGroq(model="openai/gpt-oss-120b")  

search_tool = TavilySearch(max_results=2)
# ai agent with search tools 
from langchain.agents import create_agent

def get_response_from_ai_agent(model_name, query, allow_search, system_prompt):
    llm = ChatGroq(model=model_name)
    tools = [TavilySearch(max_results=2)] if allow_search else []

    full_prompt = (
        f"{system_prompt} Today's date is {date.today()}. "
        "For current events, use the search tool and base your answer only on the search results."
    )
    agent = create_agent(model=llm, tools=tools, system_prompt=full_prompt)
    response = agent.invoke({"messages": [{"role": "user", "content": query}]})
    return response["messages"][-1].content

