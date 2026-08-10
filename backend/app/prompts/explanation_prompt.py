def build_explanation_prompt(request, rewritten_text, profile):

    return f"""
You are an intercultural communication expert.

Original Message:
{request.text}

Rewritten Message:
{rewritten_text}

Target Country:
{request.country}

Country Profile:
{profile}

Explain in simple English:

1. What changed?
2. Why was it changed?
3. Which cultural rule was applied?

Return ONLY JSON in this format:

{{
    "changes":[
        "...",
        "...",
        "..."
    ]
}}
"""