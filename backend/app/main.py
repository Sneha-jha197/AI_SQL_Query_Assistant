
from fastapi import FastAPI, HTTPException

from app.agents.sql_agent import ask_database
from app.schemas.chat import ChatRequest, ChatResponse


app = FastAPI(
    title="AI SQL Query Assistant",
    description="Ask questions about business data using natural language",
    version="1.0.0"
)


@app.get("/api/v1/health")
def health_check():
    return {"status": "healthy"}


@app.post("/api/v1/chat", response_model=ChatResponse)
def chat(request: ChatRequest):

    try:
        answer = ask_database(request.question)

        return ChatResponse(
            question=request.question,
            answer=answer
        )

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Something went wrong while processing your question."
        )
