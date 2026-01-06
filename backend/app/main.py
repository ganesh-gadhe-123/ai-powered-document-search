from fastapi import FastAPI
from pydantic import BaseModel, Field
from app.rag import ask_question

app = FastAPI(
    title="PDF Search Assistant API",
    description="""
AI-powered document search assistant.

Features:
- Search across multiple PDF documents
- Semantic search using embeddings
- Context-aware answers using local LLM (Ollama)
- ChromaDB vector storage
""",
    version="1.0.0"
)

class QuestionRequest(BaseModel):
    question: str = Field(
        ...,
        example="Explain loan EMI calculation"
    )

class AnswerResponse(BaseModel):
    answer: str = Field(
        example="EMI is calculated using principal, interest rate and loan tenure."
    )

@app.post(
    "/ask",
    response_model=AnswerResponse,
    tags=["Document Search"],
    summary="Ask question from PDFs",
    description="Search PDF documents and return AI-generated answer"
)
def ask(req: QuestionRequest):
    answer = ask_question(req.question)
    return {"answer": answer}
