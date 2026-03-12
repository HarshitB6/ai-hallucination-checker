# 🧠 AI Hallucination Checker

A Retrieval-Augmented AI reliability tool that detects hallucinations in language model responses by verifying them against external evidence.

The system retrieves relevant information, generates multiple answers using language models, and evaluates factual consistency using semantic similarity and self-consistency voting.

---

## 🚀 Features

* Retrieval-Augmented Generation (RAG)
* Multiple Answer Generation
* Self-Consistency Voting
* Sentence-Level Fact Verification
* Hallucination Risk Detection
* Evidence-Based Explanation
* Interactive Dashboard
* Query History Tracking

---

## 🏗 System Architecture

```
User Question
      ↓
Evidence Retrieval (Wikipedia)
      ↓
RAG Prompt Construction
      ↓
LLM Answer Generation
      ↓
Self-Consistency Voting
      ↓
Sentence-Level Similarity Scoring
      ↓
Hallucination Risk Classification
      ↓
Streamlit Dashboard
```

---
c:\Users\Harsh\Downloads\architecture.png
## 📊 Example

**Question**

```
What is the capital of India?
```

**Generated Answers**

```
Answer 1: New Delhi is the capital of India.
Answer 2: The capital city of India is New Delhi.
Answer 3: New Delhi.
```

**Final Answer**

```
New Delhi
```

**Reliability Score**

```
0.91 — LOW Hallucination Risk
```

**Evidence**

```
New Delhi is the capital city of India.
```

---

## 🛠 Technologies Used

* Streamlit
* Hugging Face Transformers
* Sentence Transformers
* Plotly
* NLTK
* Scikit-learn
* Wikipedia API

---

## ⚙ Installation

Clone the repository

```
git clone https://github.com/YOUR_USERNAME/ai-hallucination-checker.git
cd ai-hallucination-checker
```

Create virtual environment

```
python -m venv venv
venv\Scripts\activate
```

Install dependencies

```
pip install -r requirements.txt
```

---

## ▶ Running the Application

Start the Streamlit app

```
python -m streamlit run streamlit_app.py
```

Open in browser

```
http://localhost:8501
```

---

## 📌 How It Works

1. User asks a question
2. The system retrieves relevant evidence from Wikipedia
3. Multiple answers are generated using language models
4. Self-consistency voting selects the most reliable answer
5. Sentence-level semantic similarity verifies factual grounding
6. A hallucination risk score is calculated
7. Results are displayed in an interactive dashboard

---

## 🔮 Future Improvements

* Add vector search with FAISS
* Support multiple LLM benchmarks
* Improve fact verification with NLI models
* Integrate larger knowledge sources

---

## 👨‍💻 Author

**Harshit Bhardwaj**

AI/ML Student focused on building reliable and trustworthy AI systems.
