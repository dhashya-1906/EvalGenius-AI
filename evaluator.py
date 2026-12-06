def evaluate_answer(question, reference, answer):
    
    question_words = set(question.lower().split())
    reference_words = set(reference.lower().split())
    answer_words = set(answer.lower().split())

    # 1. Reference Alignment
    reference_score = (
        len(reference_words & answer_words)
        / max(len(reference_words), 1)
    ) * 100

    # 2. Relevance
    relevance_score = (
        len(question_words & answer_words)
        / max(len(question_words), 1)
    ) * 100

    # 3. Clarity (simple length-based estimate)
    word_count = len(answer.split())

    if word_count >= 10:
        clarity_score = 100
    elif word_count >= 5:
        clarity_score = 75
    else:
        clarity_score = 40

    # 4. Instruction Following
    instruction_score = 100 if answer.strip() else 0

    # Overall Score
    overall_score = (
        reference_score * 0.40
        + relevance_score * 0.25
        + clarity_score * 0.20
        + instruction_score * 0.15
    )

    return {
        "Reference Alignment": round(reference_score, 2),
        "Relevance": round(relevance_score, 2),
        "Clarity": clarity_score,
        "Instruction Following": instruction_score,
        "Overall Score": round(overall_score, 2)
    }