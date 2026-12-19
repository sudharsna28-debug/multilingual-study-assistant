from services.ai_service import generate_response


def generate_exam_revision(concept):
    prompt = f"""
    Explain the technical concept: {concept}

    Create a formal English exam revision card.
    Give exactly 3 short lines.
    Use simple academic English.
    Include the main definition and key idea.
    """

    return generate_response(prompt)