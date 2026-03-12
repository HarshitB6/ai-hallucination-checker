from ragas.metrics import faithfulness
from ragas import evaluate
from datasets import Dataset

def get_ragas_score(question, answer, context):

    data = {
        "question": [question],
        "answer": [answer],
        "contexts": [[context]],
        "ground_truth": [context]
    }

    dataset = Dataset.from_dict(data)

    result = evaluate(dataset, metrics=[faithfulness])

    return result