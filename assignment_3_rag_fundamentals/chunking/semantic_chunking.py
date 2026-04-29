from shared.pdf_loader import load_pdf

docs = load_pdf(
    "sample_data/attention_is_all_you_need.pdf"
)

semantic_chunks = []

for doc in docs:

    paragraphs = doc.page_content.split("\n\n")

    semantic_chunks.extend(paragraphs)

print(f"\nSemantic Chunks: {len(semantic_chunks)}")

for chunk in semantic_chunks[:3]:

    print("\n===================")

    print(chunk[:500])
