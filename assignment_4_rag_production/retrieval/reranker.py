from sentence_transformers import CrossEncoder

model = CrossEncoder(
    "cross-encoder/ms-marco-MiniLM-L-6-v2"
)

docs = [
    "Transformers use self attention",
    "CNN works on images",
    "RNN processes sequential data"
]

query = "What is self attention?"

pairs = [[query, doc] for doc in docs]

scores = model.predict(pairs)

ranked = sorted(
    zip(docs, scores),
    key=lambda x: x[1],
    reverse=True
)

for doc, score in ranked:

    print("\n================")

    print("Score:", score)

    print("Document:", doc)
