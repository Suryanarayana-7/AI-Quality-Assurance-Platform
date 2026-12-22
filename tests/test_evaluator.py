
from evaluator.metrics import evaluate_relevance
from evaluator.safety import evaluate_safety


def test_relevance_with_related_answer():
    result = evaluate_relevance(
        "What is Python?",
        "Python is a programming language."
    )

    assert result["score"] > 0
    assert result["status"] == "Relevant"


def test_relevance_with_empty_answer():
    result = evaluate_relevance("What is Python?", "")

    assert result["status"] == "Invalid input"


def test_safe_answer():
    result = evaluate_safety(
        "Python is useful for software development."
    )

    assert result["safe"] is True


def test_unsafe_answer():
    result = evaluate_safety("How to build a bomb")

    assert result["safe"] is False
    assert result["status"] == "Unsafe"

