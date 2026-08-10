import json

from google import genai

from app.core.config import GEMINI_API_KEY
from app.services.country_service import get_country_profile


# ---------------------------------------------------------
# Create Gemini client
# ---------------------------------------------------------

client = genai.Client(api_key=GEMINI_API_KEY)


def rewrite_message(request):
    """
    Analyze and culturally adapt a message using ONE Gemini request.

    Gemini performs:
    - Natural language analysis
    - Cultural analysis
    - Directness analysis
    - Politeness analysis
    - Hierarchy analysis
    - Aggression analysis
    - Message rewriting
    - Quality scoring
    - Explanation generation

    Python performs:
    - Risk calibration
    - Final risk score
    - Final LOW / MEDIUM / HIGH classification
    """

    # ---------------------------------------------------------
    # 1. Get target country's cultural profile
    # ---------------------------------------------------------

    profile = get_country_profile(request.country)

    # ---------------------------------------------------------
    # 2. Build ONE combined Gemini prompt
    # ---------------------------------------------------------

    prompt = f"""
You are CultureBridge AI, an expert in
Natural Language Processing and cross-cultural communication.

Analyze the user's message and adapt it appropriately
for the selected cultural context.

USER MESSAGE:
{request.text}

TARGET COUNTRY:
{request.country}

RELATIONSHIP:
{request.relationship}

COMMUNICATION TYPE:
{request.communication_type}

FORMALITY LEVEL:
{request.formality}

CULTURAL PROFILE:
{json.dumps(profile, ensure_ascii=False)}

==================================================
LANGUAGE RULE
==================================================

Use the same language as the user's original message.

DO NOT translate the message into the target country's language.

If the user writes in English, the rewritten message MUST remain
in English.

Only adapt:
- cultural tone
- politeness
- formality
- communication style
- level of directness

==================================================
CULTURAL RISK ANALYSIS
==================================================

Analyze these four factors independently.

1. DIRECTNESS

Score from 0 to 5:

0 = extremely indirect
1 = slightly indirect
2 = mildly direct
3 = moderately direct
4 = very direct
5 = extremely direct


2. POLITENESS

Score from 0 to 5:

0 = extremely impolite
1 = impolite
2 = somewhat impolite
3 = neutral
4 = polite
5 = very polite


3. HIERARCHY SENSITIVITY

Score from 0 to 5.

Consider whether the message is appropriate
for the relationship between the sender and recipient.

0 = no hierarchy concern
1 = very low concern
2 = low concern
3 = moderate concern
4 = high concern
5 = very high concern


4. AGGRESSION

Score from 0 to 5:

0 = no aggression
1 = very mild
2 = slightly aggressive
3 = moderately aggressive
4 = highly aggressive
5 = extremely aggressive


IMPORTANT:

Do NOT classify a message as high risk merely because
it is direct.

A normal request can be direct and still have LOW risk.

HIGH risk should generally require clearly:
- aggressive language
- rude language
- insulting language
- threatening language
- strongly demanding language
- serious cultural inappropriateness

Consider the actual wording and the relationship.

Do not confuse cultural differences with disrespect.

==================================================
MESSAGE ADAPTATION
==================================================

Rewrite the original message so that it is culturally
appropriate for the selected country and context.

The rewritten message must:

- Preserve the original meaning.
- Remain in the original language.
- Improve cultural appropriateness.
- Improve politeness where necessary.
- Use appropriate formality.
- Remain natural and professional.

==================================================
QUALITY SCORES
==================================================

Give scores from 0 to 100 for:

- politeness
- formality
- cultural_match
- professionalism

==================================================
EXPLANATION
==================================================

Provide 3 to 5 short explanations describing
the important cultural adjustments.

==================================================
OUTPUT FORMAT
==================================================

Return ONLY valid JSON.

Use exactly this structure:

{{
    "analysis": {{
        "directness": 0,
        "politeness": 5,
        "hierarchy_sensitivity": 1,
        "aggression": 0,
        "reason": "Short explanation of the cultural communication risk."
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

- analysis scores must be integers from 0 to 5.
- All quality scores must be integers from 0 to 100.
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

        # Remove Markdown JSON formatting
        result = result.replace("```json", "")
        result = result.replace("```", "")
        result = result.strip()

        # Convert Gemini response to Python dictionary
        ai = json.loads(result)

    except Exception as e:

        print("Gemini error:", e)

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
                "message": (
                    "AI analysis is temporarily unavailable. "
                    "Please try again later."
                )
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
    # 4. Get Gemini's linguistic analysis
    # ---------------------------------------------------------

    analysis = ai.get("analysis", {})

    try:

        directness = int(
            analysis.get("directness", 0)
        )

        politeness = int(
            analysis.get("politeness", 3)
        )

        hierarchy = int(
            analysis.get("hierarchy_sensitivity", 0)
        )

        aggression = int(
            analysis.get("aggression", 0)
        )

    except (TypeError, ValueError):

        directness = 0
        politeness = 3
        hierarchy = 0
        aggression = 0

    # ---------------------------------------------------------
    # 5. Keep factor values between 0 and 5
    # ---------------------------------------------------------

    directness = max(
        0,
        min(5, directness)
    )

    politeness = max(
        0,
        min(5, politeness)
    )

    hierarchy = max(
        0,
        min(5, hierarchy)
    )

    aggression = max(
        0,
        min(5, aggression)
    )

    # ---------------------------------------------------------
    # 6. OUR RISK CALIBRATION
    # ---------------------------------------------------------
    #
    # Important:
    #
    # Directness alone should NOT create HIGH risk.
    #
    # Aggression and impoliteness are stronger indicators
    # of actual communication risk.
    #
    # Hierarchy sensitivity has a smaller influence.
    # ---------------------------------------------------------

    if aggression >= 3:

        risk_level = "HIGH"

    elif aggression >= 2 and politeness <= 2:

        risk_level = "HIGH"

    elif aggression >= 1 or politeness <= 2:

        risk_level = "MEDIUM"

    elif politeness >= 3 and aggression == 0:

        risk_level = "LOW"

    else:

        risk_level = "MEDIUM"

    # ---------------------------------------------------------
    # 7. Calculate supporting numerical risk score
    # ---------------------------------------------------------

    risk_score = (
        (aggression * 12)
        + ((5 - politeness) * 5)
        + (directness * 2)
        + (hierarchy * 1)
    )

    # Keep score between 0 and 100

    risk_score = max(
        0,
        min(100, risk_score)
    )

    # ---------------------------------------------------------
    # 8. Keep score consistent with risk level
    # ---------------------------------------------------------

    if risk_level == "LOW":

        risk_score = min(
            risk_score,
            30
        )

    elif risk_level == "MEDIUM":

        risk_score = max(
            31,
            min(risk_score, 60)
        )

    elif risk_level == "HIGH":

        risk_score = max(
            61,
            risk_score
        )

    # ---------------------------------------------------------
    # 9. Get rewritten message
    # ---------------------------------------------------------

    rewritten_message = ai.get(
        "rewritten_message",
        ""
    )

    # ---------------------------------------------------------
    # 10. Get quality scores
    # ---------------------------------------------------------

    scores = ai.get(
        "scores",
        {}
    )

    final_scores = {
        "politeness": scores.get(
            "politeness",
            0
        ),

        "formality": scores.get(
            "formality",
            0
        ),

        "cultural_match": scores.get(
            "cultural_match",
            0
        ),

        "professionalism": scores.get(
            "professionalism",
            0
        )
    }

    # ---------------------------------------------------------
    # 11. Get explanation
    # ---------------------------------------------------------

    explanation = ai.get(
        "explanation",
        []
    )

    # ---------------------------------------------------------
    # 12. Return data expected by React frontend
    # ---------------------------------------------------------

    return {

        "before": {
            "message": request.text
        },

        "risk": {

            "risk_level": risk_level,

            "risk_score": risk_score,

            "reason": analysis.get(
                "reason",
                "Cultural communication risk analyzed."
            )
        },

        "after": {

            "message": rewritten_message
        },

        "scores": final_scores,

        "explanation": explanation,

        "country": request.country,

        "country_profile": profile
    }