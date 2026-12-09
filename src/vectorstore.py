
from sqlalchemy import Column, Integer, Text, DateTime, func
from sqlalchemy.dialects.postgresql import JSONB
from pgvector.sqlalchemy import Vector

from sqlalchemy.orm import declarative_base
from src.database import engine

Base = declarative_base()


class DocumentChunk(Base):
    __tablename__ = "document_chunks"

    id = Column(Integer, primary_key=True, index=True)
    content = Column(Text, nullable=False)
    embedding = Column(Vector(768), nullable=False)
    chunk_metadata = Column("metadata", JSONB, nullable=True)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )


def create_tables():
    Base.metadata.create_all(bind=engine)
    print("Document chunks table created successfully!")


if __name__ == "__main__":
    create_tables()
