
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types


class GeminiEmbedding:

    def __init__(self):

        load_dotenv()

        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            raise ValueError("GEMINI_API_KEY not found in .env")

        self.client = genai.Client(api_key=api_key)

        self.model = "gemini-embedding-001"

        self.output_dimensionality = 768

    # Embed multiple document chunks
   
    def embed_documents(self, texts: list[str], batch_size: int = 50):

        if not texts:
            return []

        all_embeddings = []

        for start in range(0, len(texts), batch_size):

            batch = texts[start:start + batch_size]

            response = self.client.models.embed_content(
                model=self.model,
                contents=batch,
                config=types.EmbedContentConfig(
                    task_type="RETRIEVAL_DOCUMENT",
                    output_dimensionality=self.output_dimensionality
                )
            )

            batch_embeddings = [
                embedding.values
                for embedding in response.embeddings
            ]

            all_embeddings.extend(batch_embeddings)

        return all_embeddings


    # Embed a user query
    def embed_query(self, text: str):

        response = self.client.models.embed_content(
            model=self.model,
            contents=text,
            config=types.EmbedContentConfig(
                task_type="RETRIEVAL_QUERY",
                output_dimensionality=self.output_dimensionality
            )
        )

        return response.embeddings[0].values
