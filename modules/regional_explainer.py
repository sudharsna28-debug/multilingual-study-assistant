from services.ai_service import generate_response


def explain_in_regional_language(concept, language):
    prompt = f"""
    Explain the technical concept: {concept}

    Language: {language}

    Instructions:
    - Explain in simple conversational language.
    - Use everyday words.
    - Make it easy for engineering students to understand.
    - Avoid complicated technical terms.
    """

    return generate_response(prompt)