def build_risk_prompt(request, profile):

    return f"""
You are a cross-cultural communication expert.

Analyze the message for cultural communication risk.

Message:
{request.text}

Target Country:
{request.country}

Relationship:
{request.relationship}

Communication Type:
{request.communication_type}

Formality:
{request.formality}

Country Profile:
{profile}

Return ONLY valid JSON.

{{
    "risk_level": "LOW | MEDIUM | HIGH",
    "risk_score": 0,
    "reason": ""
}}

Rules:
- Risk reason must be under 12 words.
- Do not rewrite the message.
- Return only JSON.
"""