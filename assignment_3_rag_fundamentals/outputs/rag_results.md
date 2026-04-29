# RAG Fundamentals Assignment

## Implemented Features

- PDF ingestion
- Embedding generation
- ChromaDB vector storage
- Similarity retrieval
- Chunking strategy comparison

---

# Chunking Strategies

## 1. Fixed Chunking

- chunk_size = 500
- overlap = 0

### Pros
- Fast
- Simple

### Cons
- Context can break between chunks

---

## 2. Overlapping Chunking

- chunk_size = 500
- overlap = 100

### Pros
- Better context continuity
- Improved retrieval quality

### Cons
- Increased storage usage

---

## 3. Semantic Chunking

### Pros
- Better meaning preservation
- More natural chunk boundaries

### Cons
- Slower processing

---

# Retrieval Insights

## Best Strategy

Overlapping chunking produced the best balance between:
- precision
- recall
- contextual continuity

Semantic chunking performed best for conceptual understanding.

Fixed chunking was the fastest but occasionally lost context.

---

# Conclusion

Chunking strategy directly impacts retrieval quality in RAG systems.
Better chunking improves downstream LLM response quality.
