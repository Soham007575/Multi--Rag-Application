
from src.data_manager import load_all_documents
from src.chunking import create_chunks
from src.embeddings import GeminiEmbedding
from src.store_embeddings import store_embeddings


# Step 1: Load documents
documents = load_all_documents()

# Step 2: Create chunks
chunks = create_chunks(documents)

# Step 3: Generate embeddings
embedding_model = GeminiEmbedding()

texts = [chunk.page_content for chunk in chunks]

embeddings = embedding_model.embed_documents(texts)

print("Total chunks:", len(chunks))
print("Total embeddings:", len(embeddings))

# Step 4: Store in PostgreSQL
store_embeddings(chunks, embeddings)
