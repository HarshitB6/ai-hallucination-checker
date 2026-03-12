from transformers import pipeline
import streamlit as st

@st.cache_resource
def load_nli():
    return pipeline(
        "text-classification",
        model="MoritzLaurer/deberta-v3-base-mnli"
    )

def explain_fact(answer, contexts):

    nli = load_nli()

    best_context = ""
    best_score = 0

    for context in contexts:

        result = nli(
            f"premise: {context} hypothesis: {answer}"
        )[0]

        score = result["score"]

        if score > best_score:
            best_score = score
            best_context = context

    if best_score > 0.8:
        explanation = "Evidence strongly supports the answer."
    elif best_score > 0.5:
        explanation = "Evidence partially supports the answer."
    else:
        explanation = "Evidence contradicts or does not support the answer."

    return explanation, best_context