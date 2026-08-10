import json

from google import genai

from app.core.config import GEMINI_API_KEY
from app.services.country_service import get_country_profile


# Create Gemini client
client = genai.Client(api_key=GEMINI_API_KEY)


def rewrite_message(request):
    """
    Analyze and culturally adapt a message using a single Gemini request.

    The response contains:
    - Original message
    - Cultural risk
    - Adapted message
    - Scores
    - Explanation
    - Country profile
    """

    # ---------------------------------------------------------
    # 1. Get target country's cultural profile
    # ---------------------------------------------------------

    profile = get_country_profile(request.country)

    # ---------------------------------------------------------
    # 2. Build ONE combined prompt
    # ---------------------------------------------------------

    prompt = f"""
You are CultureBridge AI, an expert in cross-cultural communication.

Analyze the user's message and adapt it appropriately for the target culture.

USER MESSAGE:
{request.text}

TARGET COUNTRY:
{request.country}

OUTPUT LANGUAGE:
Use the same language as the user's original message.

IMPORTANT LANGUAGE RULE:
Do NOT translate the message into the target country's language.
Only adapt the cultural tone, politeness, formality, and communication style.
For example, if the user writes in English and the target country is Japan,
the rewritten message must remain in English.
RELATIONSHIP:
{request.relationship}

COMMUNICATION TYPE:
{request.communication_type}

FORMALITY LEVEL:
{request.formality}

CULTURAL PROFILE:
{json.dumps(profile, ensure_ascii=False)}

Your task is to:

1. Analyze the cultural risk of the original message.
2. Give a risk level: LOW, MEDIUM, or HIGH.
3. Give a risk score from 0 to 100.
4. Explain why the message may cause cultural misunderstanding.
5. Rewrite the message so it is culturally appropriate for the target country.
6. Give scores from 0 to 100 for:
   - politeness
   - formality
   - cultural_match
   - professionalism
7. Give 3 to 5 short explanations describing the important changes.

Return ONLY valid JSON.

Use exactly this structure:

{{
    "risk": {{
        "risk_level": "LOW",
        "risk_score": 20,
        "reason": "Short explanation of the cultural risk."
    }},

    "rewritten_message": "The culturally adapted message.",

    "scores": {{
        "politeness": 90,
        "formality": 90,
        "cultural_match": 95,
        "professionalism": 90
    }},

    "explanation": [
        "First important cultural adjustment.",
        "Second important cultural adjustment.",
        "Third important cultural adjustment."
    ]
}}

IMPORTANT:
- risk_score must be an integer between 0 and 100.
- All score values must be integers between 0 and 100.
- Do not include Markdown.
- Do not include ```json.
- Return JSON only.
"""

    # ---------------------------------------------------------
    # 3. ONE Gemini request
    # ---------------------------------------------------------

    try:

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

        result = response.text.strip()

        # -----------------------------------------------------
        # 4. Clean possible Markdown formatting
        # -----------------------------------------------------

        result = result.replace("```json", "")
        result = result.replace("```", "")
        result = result.strip()

        # -----------------------------------------------------
        # 5. Convert Gemini response to Python dictionary
        # -----------------------------------------------------

        ai = json.loads(result)

    except Exception as e:

        print("Gemini error:", e)

        # Return a safe response instead of crashing FastAPI
        return {
            "before": {
                "message": request.text
            },

            "risk": {
                "risk_level": "UNKNOWN",
                "risk_score": 0,
                "reason": "AI analysis is temporarily unavailable."
            },

            "after": {
                "message": "AI analysis is temporarily unavailable. Please try again later."
            },

            "scores": {
                "politeness": 0,
                "formality": 0,
                "cultural_match": 0,
                "professionalism": 0
            },

            "explanation": [
                "The AI service could not process the request.",
                "Please try again after the Gemini API becomes available."
            ],

            "country": request.country,

            "country_profile": profile
        }

    # ---------------------------------------------------------
    # 6. Return data expected by React frontend
    # ---------------------------------------------------------

    return {
        "before": {
            "message": request.text
        },

        "risk": {
            "risk_level": ai.get("risk", {}).get(
                "risk_level",
                "UNKNOWN"
            ),

            "risk_score": ai.get("risk", {}).get(
                "risk_score",
                0
            ),

            "reason": ai.get("risk", {}).get(
                "reason",
                "No risk explanation available."
            )
        },

        "after": {
            "message": ai.get(
                "rewritten_message",
                ""
            )
        },

        "scores": {
            "politeness": ai.get("scores", {}).get(
                "politeness",
                0
            ),

            "formality": ai.get("scores", {}).get(
                "formality",
                0
            ),

            "cultural_match": ai.get("scores", {}).get(
                "cultural_match",
                0
            ),

            "professionalism": ai.get("scores", {}).get(
                "professionalism",
                0
            )
        },

        "explanation": ai.get(
            "explanation",
            []
        ),

        "country": request.country,

        "country_profile": profile
    }