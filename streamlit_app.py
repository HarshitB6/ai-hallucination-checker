import streamlit as st
import plotly.graph_objects as go
import pandas as pd
from collections import Counter

from generate_answer import generate_multiple_answers
from retrieve_context import get_context
from similarity_check import similarity_score
from fact_explainer import explain_fact


def choose_best_answer(answers):
    cleaned = [a.strip().lower() for a in answers]
    return Counter(cleaned).most_common(1)[0][0]


st.title("AI Hallucination Checker")

question = st.text_input("Ask a question")

if question:

    # Retrieve evidence
    contexts = get_context(question)

    # Generate multiple answers
    answers = generate_multiple_answers(question, contexts)

    # Choose best answer via voting
    final_answer = choose_best_answer(answers)

    # Similarity score
    final_score = similarity_score(final_answer, contexts)

    # Risk classification
    if final_score > 0.8:
        risk = "LOW hallucination risk"
    elif final_score > 0.5:
        risk = "MEDIUM hallucination risk"
    else:
        risk = "HIGH hallucination risk"

    explanation, best_context = explain_fact(final_answer, contexts)

    st.subheader("Generated Answers")

    for i, ans in enumerate(answers, 1):
        st.write(f"Answer {i}: {ans}")

    st.subheader("Chosen Answer")
    st.write(final_answer)

    st.subheader("Evidence Sources")

    for i, c in enumerate(contexts, 1):
        st.write(f"Source {i}: {c}")

    st.subheader("Reliability Score")

    st.progress(float(final_score))
    st.write("Score:", float(final_score))

    st.subheader("Risk Level")
    st.write(risk)

    st.subheader("Fact Check Explanation")
    st.write(explanation)

    st.subheader("Most Relevant Evidence")
    st.write(best_context)

    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=float(final_score) * 100,
        title={"text": "Reliability %"},
        gauge={
            "axis": {"range": [0, 100]},
            "steps": [
                {"range": [0, 50], "color": "red"},
                {"range": [50, 80], "color": "orange"},
                {"range": [80, 100], "color": "lightgreen"},
            ],
        }
    ))

    st.plotly_chart(fig)

    if "history" not in st.session_state:
        st.session_state.history = []

    st.session_state.history.append({
        "Question": question,
        "Answer": final_answer,
        "Score": float(final_score),
        "Risk": risk
    })

st.subheader("Query History")

if "history" in st.session_state and st.session_state.history:
    df = pd.DataFrame(st.session_state.history)
    st.dataframe(df)