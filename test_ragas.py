from ragas.metrics import faithfulness
from ragas.evaluate import evaluate
from datasets import Dataset

data = {
    "question": ["Who discovered gravity?"],
    "answer": ["Albert Einstein discovered gravity."],
    "contexts": [["Isaac Newton discovered gravity in the 17th century."]],
    "ground_truth": ["Isaac Newton discovered gravity."]
}

dataset = Dataset.from_dict(data)

result = evaluate(dataset, metrics=[faithfulness])

print(result)