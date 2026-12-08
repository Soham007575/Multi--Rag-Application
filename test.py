
from src.data_manager import collect_documents
from src.chunking import create_chunks
from src.embeddings import GeminiEmbedding


# 1. Load documents
documents = collect_documents()

# 2. Create chunks
chunks = create_chunks(documents)

# 3. Initialize embedding model
embedding_model = GeminiEmbedding()

# 4. Convert chunks into vectors
texts = [chunk.page_content for chunk in chunks[:5]]

embeddings = embedding_model.embed_documents(texts)

# 5. Check results
print("Total chunks:", len(texts))
print("Total embeddings:", len(embeddings))

for i, embedding in enumerate(embeddings):

    print(f"\nChunk {i + 1}")
    print("Vector dimensions:", len(embedding))
    print("Original metadata:", chunks[i].metadata)
