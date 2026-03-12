from transformers import pipeline
import streamlit as st

@st.cache_resource
def load_models():

    model = pipeline(
        "text-generation",
        model="sshleifer/tiny-gpt2"
    )

    return model


def generate_multiple_answers(question, contexts, n=3):

    model = load_models()

    evidence = " ".join(contexts)

    prompt = f"""
Use the evidence below to answer the question.

Evidence:
{evidence}

Question:
{question}

Answer:
"""

    answers = []

    for _ in range(n):

        output = model(
            prompt,
            max_length=120,
            do_sample=True,
            temperature=0.7
        )[0]["generated_text"]

        answers.append(output)

    return answers