from fastapi import APIRouter, HTTPException

from app.models.schemas import CultureRequest
from app.services.gemini_service import rewrite_message


router = APIRouter()


@router.post("/adapt")
def adapt_message(request: CultureRequest):
    """
    Adapt a message for the selected cultural context.

    The Gemini service handles:
    - Cultural risk analysis
    - Message adaptation
    - Communication scores
    - Explanation
    - Country profile
    """

    try:
        result = rewrite_message(request)

        return result

    except Exception as e:
        print("Adapt API error:", e)

        raise HTTPException(
            status_code=500,
            detail="Unable to process the message."
        )