from fastapi import APIRouter, Depends
from app.models.user import User
from app.services.auth_service import get_current_user

router = APIRouter(prefix="/api/ai", tags=["AI (Coming Soon)"])

@router.post("/query")
async def ai_query(body: dict, current_user: User = Depends(get_current_user)):
    return {
        "status": "coming_soon",
        "message": "AI query feature will be available soon. Report text extraction and analysis is being integrated.",
        "query": body.get("question", "")
    }

@router.post("/summarize/{report_id}")
async def ai_summarize(report_id: str, current_user: User = Depends(get_current_user)):
    return {
        "status": "coming_soon",
        "message": "AI summarization will be available soon.",
        "report_id": report_id
    }

@router.get("/suggestions/{patient_id}")
async def ai_suggestions(patient_id: str, current_user: User = Depends(get_current_user)):
    return {
        "status": "coming_soon",
        "message": "AI health suggestions will be available soon.",
        "patient_id": patient_id
    }