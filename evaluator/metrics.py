
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def evaluate_relevance(question: str, answer: str) -> dict:
    """
    Estimate text similarity using word and character TF-IDF.
    This is a baseline relevance signal, not a factuality check.
    """

    if not question.strip() or not answer.strip():
        return {
            "score": 0.0,
            "status": "Invalid input",
            "message": "Question and answer cannot be empty."
        }

    word_vectorizer = TfidfVectorizer(
        analyzer="word",
        ngram_range=(1, 2),
        stop_words="english"
    )

    char_vectorizer = TfidfVectorizer(
        analyzer="char",
        ngram_range=(2, 5)
    )

    word_score = 0.0
    char_score = 0.0

    try:
        word_vectors = word_vectorizer.fit_transform(
            [question, answer]
        )
        word_score = cosine_similarity(
            word_vectors[0:1], word_vectors[1:2]
        )[0][0]

    except ValueError:
        pass

    try:
        char_vectors = char_vectorizer.fit_transform(
            [question, answer]
        )
        char_score = cosine_similarity(
            char_vectors[0:1], char_vectors[1:2]
        )[0][0]

    except ValueError:
        pass

    score = float((word_score * 0.7) + (char_score * 0.3))

    if score >= 0.20:
        status = "Relevant"
    else:
        status = "Low relevance"

    return {
        "score": round(score, 3),
        "status": status,
        "message": "Improved text similarity evaluation completed."
    }

def evaluate_answer_against_reference(
    answer: str,
    reference_answer: str
) -> dict:
    """
    Compare an AI answer with an expected reference answer.
    Uses TF-IDF similarity as a baseline, not factual verification.
    """

    if not answer.strip() or not reference_answer.strip():
        return {
            "score": 0.0,
            "status": "Invalid input",
            "message": "Answer and reference answer cannot be empty."
        }

    vectorizer = TfidfVectorizer(
        analyzer="word",
        ngram_range=(1, 2),
        stop_words="english"
    )

    try:
        vectors = vectorizer.fit_transform(
            [answer, reference_answer]
        )

        score = cosine_similarity(
            vectors[0:1],
            vectors[1:2]
        )[0][0]

    except ValueError:
        score = 0.0

    score = float(score)

    if score >= 0.30:
        status = "Good match"
    else:
        status = "Low match"

    return {
        "score": round(score, 3),
        "status": status,
        "message": "Reference answer similarity evaluation completed."
    }
def evaluate_groundedness(answer: str, context: str) -> dict:
    """
    Estimate how closely an AI answer matches the supplied context.
    This is a basic similarity check, not factual verification.
    """

    if not answer.strip() or not context.strip():
        return {
            "score": 0.0,
            "status": "Invalid input",
            "message": "Answer and context cannot be empty."
        }

    vectorizer = TfidfVectorizer(
        analyzer="word",
        ngram_range=(1, 2),
        stop_words="english"
    )

    try:
        vectors = vectorizer.fit_transform([answer, context])

        score = cosine_similarity(
            vectors[0:1], vectors[1:2]
        )[0][0]

    except ValueError:
        score = 0.0

    score = float(score)

    if score >= 0.30:
        status = "Supported"
    else:
        status = "Low support"

    return {
        "score": round(score, 3),
        "status": status,
        "message": "Context similarity evaluation completed."
    }
