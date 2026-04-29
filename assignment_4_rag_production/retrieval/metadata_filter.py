documents = [

    {
        "text": "Self attention explanation",
        "section": "attention"
    },

    {
        "text": "CNN image processing",
        "section": "vision"
    }
]

query_section = "attention"

filtered_docs = [

    doc for doc in documents

    if doc["section"] == query_section
]

print("\nFiltered Documents:\n")

for doc in filtered_docs:

    print(doc["text"])
