from langchain_text_splitters import RecursiveCharacterTextSplitter

from langchain_community.vectorstores import Chroma

from langchain_community.embeddings import SentenceTransformerEmbeddings

from shared.pdf_loader import load_pdf

# LOAD PDF

docs = load_pdf(
    "sample_data/attention_is_all_you_need.pdf"
)

print(f"\nLoaded Pages: {len(docs)}")

# CHUNKING

splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)

chunks = splitter.split_documents(docs)

print(f"\nTotal Chunks: {len(chunks)}")

# EMBEDDINGS

embedding = SentenceTransformerEmbeddings(
    model_name="all-MiniLM-L6-v2"
)

# VECTOR DB

db = Chroma.from_documents(
    chunks,
    embedding,
    persist_directory="./assignment_3_rag_fundamentals/vectordb"
)

print("\nVector DB Created Successfully")

# QUERY

query = "What is self attention?"

results = db.similarity_search(query, k=3)

# OUTPUT

for i, result in enumerate(results):

    print("\n===================")

    print(f"RESULT {i+1}")

    print(result.page_content[:500])
