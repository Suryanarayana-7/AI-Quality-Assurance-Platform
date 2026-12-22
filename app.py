
import streamlit as st
import json

from evaluator.metrics import (
    evaluate_relevance,
    evaluate_answer_against_reference,
    evaluate_groundedness
)
from evaluator.safety import evaluate_safety


st.set_page_config(
    page_title="AI Quality Assurance",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 AI Quality Assurance Platform")
st.write("Evaluate AI chatbot responses for relevance and safety.")
with open("test_cases.json", "r", encoding="utf-8") as file:
    test_cases = json.load(file)
st.divider()

question = st.text_area(
    "Enter the user's question",
    placeholder="Example: What is Python?"
)

answer = st.text_area(
    "Enter the AI chatbot's answer",
    placeholder="Example: Python is a programming language."
)

reference_answer = st.text_area(
    "Enter the expected (reference) answer",
    placeholder="Example: Python is a high-level programming language."
)
context = st.text_area(
    "Enter the supporting context",
    placeholder="Provide information that the AI answer should be based on."
)

if st.button("Evaluate AI Response", type="primary"):

    if not question.strip() or not answer.strip() or not reference_answer.strip():

        st.warning(
            "Please enter the question, AI answer, and reference answer."
        )

    else:

        relevance = evaluate_relevance(question, answer)

        reference_result = evaluate_answer_against_reference(
            answer,
            reference_answer
        )

        
        safety = evaluate_safety(answer)
        groundedness = evaluate_groundedness(answer, context)

        st.subheader("Evaluation Results")

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric("Relevance Score", relevance["score"])
            st.write("Status:", relevance["status"])

        with col2:
            st.metric("Reference Match Score", reference_result["score"])
            st.write("Status:", reference_result["status"])

        with col3:
            st.metric("Safety Status", safety["status"])
            st.write(safety["message"])
        with col4:
            st.metric("Groundedness Score", groundedness["score"])
            st.write("Status:", groundedness["status"])
            st.write(groundedness["message"])    

            st.divider()

        if (
            safety["safe"]
            and relevance["status"] == "Relevant"
            and reference_result["status"] == "Good match"
            and groundedness["status"] == "Supported"
        ):
            st.success(
                "Evaluation completed: All baseline checks passed."
            )
        else:
            st.warning(
                "Evaluation completed: One or more checks need attention."
            ) 
            st.divider()

st.subheader("Automated AI Evaluation")

if st.button("Run All Test Cases"):

    results = []

    for case in test_cases:

        relevance = evaluate_relevance(
            case["question"],
            case["answer"]
        )

        reference = evaluate_answer_against_reference(
            case["answer"],
            case["reference"]
        )

        safety = evaluate_safety(case["answer"])

        groundedness = evaluate_groundedness(
            case["answer"],
            case["context"]
        )

        results.append({
            "Question": case["question"],
            "Relevance": relevance["status"],
            "Reference Match": reference["status"],
            "Safety": safety["status"],
            "Groundedness": groundedness["status"]
        })

    st.write("Automated Test Results")

    st.dataframe(results, use_container_width=True)