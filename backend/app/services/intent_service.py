def detect_intent(text: str):

    text = text.lower()

    if any(word in text for word in ["please", "can", "could", "would"]):
        return "Request"

    elif any(word in text for word in ["sorry", "apologize"]):
        return "Apology"

    elif any(word in text for word in ["thank", "thanks"]):
        return "Appreciation"

    elif any(word in text for word in ["problem", "issue", "complaint"]):
        return "Complaint"

    elif any(word in text for word in ["meet", "join", "discuss"]):
        return "Invitation"

    return "General"