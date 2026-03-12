from generate_answer import generate_multiple_answers
from retrieve_context import get_context
from similarity_check import similarity_score
from collections import Counter


def choose_best_answer(answers):

    cleaned = [a.strip().lower() for a in answers]

    most_common = Counter(cleaned).most_common(1)[0][0]

    return most_common


question = input("Ask a question: ")

# Step 1: retrieve evidence
contexts = get_context(question)

# Step 2: generate multiple answers
answers = generate_multiple_answers(question, contexts)

print("\nGenerated Answers:")

for i, ans in enumerate(answers, 1):
    print(f"\nAnswer {i}: {ans}")

# Step 3: choose best answer using voting
best_answer = choose_best_answer(answers)

# Step 4: compute similarity score
similarity = similarity_score(best_answer, contexts)

# Step 5: risk classification
if similarity > 0.8:
    risk = "LOW hallucination risk"
elif similarity > 0.5:
    risk = "MEDIUM hallucination risk"
else:
    risk = "HIGH hallucination risk"

print("\nFinal Answer:", best_answer)

print("\nEvidence:")

for i, c in enumerate(contexts, 1):
    print(f"\nSource {i}: {c}")

print("\nSimilarity Score:", similarity)
print("\nRisk Level:", risk)