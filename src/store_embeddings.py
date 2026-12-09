
from src.vectorstore import DocumentChunk
from src.database import SessionLocal


def store_embeddings(chunks, embeddings):

    db = SessionLocal()

    try:
        if len(chunks) != len(embeddings):
            raise ValueError("Chunks and embeddings count do not match!")

        records = []

        for chunk, embedding in zip(chunks, embeddings):

            record = DocumentChunk(
                content=chunk.page_content,
                embedding=embedding,
                chunk_metadata=chunk.metadata
            )

            records.append(record)

        db.add_all(records)
        db.commit()

        print(f"[INFO] Successfully stored {len(records)} chunks!")

    except Exception as e:
        db.rollback()
        print("[ERROR] Failed to store embeddings:", e)

    finally:
        db.close()


if __name__ == "__main__":
    print("Embedding storage module loaded successfully!")
