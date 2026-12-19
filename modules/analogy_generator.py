from services.ai_service import generate_response


def generate_analogy(concept, language):
    prompt = f"""
    Explain the technical concept: {concept}

    Language: {language}

    Give one simple, relatable everyday life analogy.
    Make it easy for an engineering student to understand.
    Keep it short and clear.
    """

    return generate_response(prompt)