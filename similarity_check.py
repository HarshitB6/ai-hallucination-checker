from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import nltk

nltk.download("punkt")

model = SentenceTransformer("all-MiniLM-L6-v2")

def similarity_score(answer, contexts):

    answer_vec = model.encode(answer)

    best_score = 0

    for context in contexts:

        sentences = nltk.sent_tokenize(context)

        for sentence in sentences:

            sent_vec = model.encode(sentence)

            score = cosine_similarity([answer_vec], [sent_vec])[0][0]

            if score > best_score:
                best_score = score

    return best_score