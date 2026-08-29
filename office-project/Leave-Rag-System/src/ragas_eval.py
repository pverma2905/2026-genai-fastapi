from ragas import evaluate

from ragas.metrics import (
    faithfulness,
    answer_relevancy
)


dataset=[
{
"question":
"How many leaves Rahul used?",

"answer":
"Rahul used 5 leaves",

"context":
"Rahul leave record shows 5 leaves"
}
]



result=evaluate(
    dataset,
    metrics=[
        faithfulness,
        answer_relevancy
    ]
)


print(result)