import json

from google import genai

from app.core.config import GEMINI_API_KEY
from app.prompts.risk_prompt import build_risk_prompt
from app.services.country_service import get_country_profile


client = genai.Client(api_key=GEMINI_API_KEY)


def detect_risk(request):

    profile = get_country_profile(request.country)

    prompt = build_risk_prompt(request, profile)

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    result = response.text.strip()

    # Remove markdown JSON formatting if Gemini adds it
    result = (
        result
        .replace("```json", "")
        .replace("```", "")
        .strip()
    )

    try:

        data = json.loads(result)

        risk_level = str(
            data.get("risk_level", "UNKNOWN")
        ).upper()

        # Calculate a consistent score from risk level
        if risk_level == "LOW":
            risk_score = 20

        elif risk_level == "MEDIUM":
            risk_score = 50

        elif risk_level == "HIGH":
            risk_score = 80

        else:
            risk_level = "MEDIUM"
            risk_score = 50

        return {
            "risk_level": risk_level,
            "risk_score": risk_score,
            "reason": data.get(
                "reason",
                "Cultural communication risk detected."
            )
        }

    except (json.JSONDecodeError, AttributeError, TypeError):

        return {
            "risk_level": "MEDIUM",
            "risk_score": 50,
            "reason": "The message may require cultural adaptation."
        }