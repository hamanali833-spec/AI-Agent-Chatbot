#setup pydantic Model (schema validation)
from pydantic import BaseModel
class RequestState(BaseModel):
    model_name: str
    system_prompt: str
    messages: list[str]
    allow_search: bool

#setup  ai agent from frontend request 
from fastapi import FastAPI
from ai_agent import get_response_from_ai_agent

ALLOWED_MODEL_NAMES = ["openai/gpt-oss-120b", "openai/gpt-oss-20b",
                       "llama-3.3-70b-versatile", "llama-3.1-8b-instant"]

app = FastAPI(title="LangGraph AI Agent")
@app.post("/chat")
def chat_endpoint(request: RequestState):
    """API endpoint to interact with the chatbot using LangGraph and search tools."""
    if request.model_name not in ALLOWED_MODEL_NAMES:
        return {"error": "Invalid model name. Kindly select a valid AI model"}

    query = request.messages[-1]
    response = get_response_from_ai_agent(
        request.model_name, query, request.allow_search, request.system_prompt
    )
    return {"response": response}
# run app & explore swagger ui docs
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=9999)
