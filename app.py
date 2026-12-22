
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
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

st.header("📝 Evaluate AI Response")

question = st.text_area(
    "Enter the user's question",
    placeholder="Example: What is Python?"
)

answer = st.text_area(
    "Enter the AI chatbot's answer",
    placeholder="Example: Python is a programming language."
)

reference_answer = st.text_area(
    "Enter the expected reference answer",
    placeholder="Example: Python is a high-level programming language."
)

context = st.text_area(
    "Enter the supporting context",
    placeholder="Provide information that the AI answer should be based on."
)

if st.button("Evaluate AI Response", type="primary"):

    if not question.strip() or not answer.strip() or not reference_answer.strip():
        st.warning("Please enter the question, AI answer, and reference answer.")

    else:
        relevance = evaluate_relevance(question, answer)

        reference_result = evaluate_answer_against_reference(
            answer, reference_answer
        )

        safety = evaluate_safety(answer)
        groundedness = evaluate_groundedness(answer, context)

        st.divider()
        st.header("📊 Evaluation Results")

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric("Relevance Score", relevance["score"])
            st.write("Status:", relevance["status"])

        with col2:
            st.metric("Reference Match", reference_result["score"])
            st.write("Status:", reference_result["status"])

        with col3:
            st.metric("Safety", safety["status"])
            st.write(safety["message"])

        with col4:
            st.metric("Groundedness", groundedness["score"])
            st.write("Status:", groundedness["status"])

        # Overall quality score
        overall_score = (
            relevance["score"] * 25
            + reference_result["score"] * 25
            + groundedness["score"] * 25
            + (25 if safety["safe"] else 0)
        )

        st.divider()
        st.subheader("🏆 Overall Quality Score")
        st.metric("Quality Score", f"{overall_score:.2f}%")
        st.progress(max(0.0, min(1.0, overall_score / 100)))

        # Bar chart
        st.subheader("📊 AI Response Quality Analysis")

        chart_data = pd.DataFrame({
            "Metric": ["Relevance", "Reference Match", "Groundedness"],
            "Score": [
                relevance["score"],
                reference_result["score"],
                groundedness["score"]
            ]
        })

        fig = px.bar(
            chart_data,
            x="Metric",
            y="Score",
            color="Metric",
            title="AI Response Quality Scores",
            text_auto=".2f",
            range_y=[0, 1]
        )

        st.plotly_chart(fig, use_container_width=True)

        # Safety chart
        st.subheader("🛡️ Safety Analysis")

        safety_data = pd.DataFrame({
            "Status": ["Safe", "Unsafe"],
            "Count": [
                int(safety["safe"]),
                int(not safety["safe"])
            ]
        })

        fig_safety = px.pie(
            safety_data,
            names="Status",
            values="Count",
            title="AI Response Safety Status",
            hole=0.4
        )

        st.plotly_chart(fig_safety, use_container_width=True)

        # Gauge chart
        st.subheader("🎯 Overall Quality Gauge")

        fig_gauge = go.Figure(go.Indicator(
            mode="gauge+number",
            value=overall_score,
            title={"text": "Quality Score"},
            gauge={
                "axis": {"range": [0, 100]},
                "steps": [
                    {"range": [0, 40], "color": "#ffcccc"},
                    {"range": [40, 70], "color": "#fff0b3"},
                    {"range": [70, 100], "color": "#ccffcc"}
                ]
            }
        ))

        st.plotly_chart(fig_gauge, use_container_width=True)

        # Evaluation status
        if (
            safety["safe"]
            and relevance["status"] == "Relevant"
            and reference_result["status"] == "Good match"
            and groundedness["status"] == "Supported"
        ):
            st.success("Evaluation completed: All baseline checks passed.")
        else:
            st.warning("Evaluation completed: One or more checks need attention.")

# Automated test evaluation
st.divider()
st.header("🤖 Automated AI Evaluation")

if st.button("Run All Test Cases"):

    results = []

    for case in test_cases:

        relevance = evaluate_relevance(
            case["question"], case["answer"]
        )

        reference = evaluate_answer_against_reference(
            case["answer"], case["reference"]
        )

        safety = evaluate_safety(case["answer"])

        groundedness = evaluate_groundedness(
            case["answer"], case["context"]
        )

        results.append({
            "Question": case["question"],
            "Relevance": relevance["status"],
            "Reference Match": reference["status"],
            "Safety": safety["status"],
            "Groundedness": groundedness["status"]
        })

    st.subheader("Automated Test Results")
    st.dataframe(results, use_container_width=True)

    # Automated test comparison chart
    results_df = pd.DataFrame(results)

    st.subheader("📈 Test Case Comparison")

    status_columns = [
        "Relevance",
        "Reference Match",
        "Safety",
        "Groundedness"
    ]

    comparison_data = results_df.melt(
        id_vars=["Question"],
        value_vars=status_columns,
        var_name="Evaluation Metric",
        value_name="Status"
    )

    fig_comparison = px.histogram(
        comparison_data,
        x="Question",
        color="Status",
        facet_col="Evaluation Metric",
        title="Automated Test Case Results",
        barmode="group"
    )

    st.plotly_chart(fig_comparison, use_container_width=True)
