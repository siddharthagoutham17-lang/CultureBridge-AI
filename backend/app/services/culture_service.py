from app.services.gemini_service import rewrite_message


def adapt_culture(request):
    return rewrite_message(request)