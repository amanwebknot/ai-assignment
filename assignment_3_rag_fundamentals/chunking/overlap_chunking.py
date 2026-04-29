from langchain_text_splitters import RecursiveCharacterTextSplitter

from shared.pdf_loader import load_pdf

docs = load_pdf(
    "sample_data/attention_is_all_you_need.pdf"
)

splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)

chunks = splitter.split_documents(docs)

print(f"\nOverlap Chunks: {len(chunks)}")

for chunk in chunks[:2]:

    print("\n===================")

    print(chunk.page_content[:500])
