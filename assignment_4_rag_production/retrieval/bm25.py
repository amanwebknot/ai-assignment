from rank_bm25 import BM25Okapi

documents = [
    "Transformers use self attention",
    "CNN is used for image processing",
    "RNN works well for sequences",
    "Vector databases store embeddings"
]

tokenized_docs = [doc.split(" ") for doc in documents]

bm25 = BM25Okapi(tokenized_docs)

query = "self attention"

scores = bm25.get_scores(query.split(" "))

for doc, score in zip(documents, scores):

    print("\n================")

    print("Document:", doc)

    print("Score:", score)
