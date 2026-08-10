def build_risk_prompt(request, profile):

    return f"""
You are a cross-cultural communication analysis system.

Analyze the user's message for potential cultural communication risk.

IMPORTANT:
Do not automatically classify a message as HIGH simply because it is
direct or because the target culture prefers indirect communication.

Evaluate the actual language used in the message together with:
- target culture
- relationship
- communication type
- formality
- cultural profile

TARGET COUNTRY:
{request.country}

RELATIONSHIP:
{request.relationship}

COMMUNICATION TYPE:
{request.communication_type}

FORMALITY:
{request.formality}

CULTURAL PROFILE:
{profile}

USER MESSAGE:
{request.text}


Evaluate these four factors using a score from 0 to 5.

1. DIRECTNESS
0 = very indirect
1 = slightly direct
2 = mildly direct
3 = moderately direct
4 = very direct
5 = extremely direct

2. POLITENESS
0 = extremely impolite
1 = impolite
2 = somewhat impolite
3 = neutral
4 = polite
5 = very polite

3. HIERARCHY_SENSITIVITY
0 = no hierarchy concern
1 = very low concern
2 = low concern
3 = moderate concern
4 = high concern
5 = very high concern

Consider whether the message is appropriate for the relationship,
especially when communicating with a senior person.

4. AGGRESSION
0 = no aggression
1 = very mild
2 = slightly aggressive
3 = moderately aggressive
4 = highly aggressive
5 = extremely aggressive


IMPORTANT RULES:

- A normal request should not automatically be considered HIGH risk.
- Directness alone does not mean the message is culturally inappropriate.
- A polite direct request may have LOW or MEDIUM risk.
- HIGH risk should generally require clearly aggressive, rude,
  insulting, threatening, or strongly inappropriate communication.
- Consider the relationship and communication type.
- Do not confuse cultural difference with actual disrespect.
- Do not translate the message.
- Focus on cultural communication risk.


Return ONLY valid JSON.

Use exactly this structure:

{{
    "directness": 0,
    "politeness": 5,
    "hierarchy_sensitivity": 1,
    "aggression": 0,
    "reason": "Brief explanation of the cultural communication risk."
}}

All four scores must be integers from 0 to 5.

Do not include Markdown.
Do not include ```json.
Return JSON only.
"""