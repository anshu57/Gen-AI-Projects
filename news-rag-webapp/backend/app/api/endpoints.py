from fastapi import APIRouter, HTTPException
from app.services.llm_service import generate_answer
from app.services.vector_db_service import retrieve_articles

router = APIRouter()

@router.get("/articles")
async def get_articles(query: str):
    try:
        articles = retrieve_articles(query)
        return {"articles": articles}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/ask")
async def ask_question(question: str):
    try:
        answer = generate_answer(question)
        return {"answer": answer}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))