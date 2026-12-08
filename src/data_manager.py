from pathlib import Path
from typing import List, Optional
from langchain_core.documents import Document

from src.offline_data_loader import load_all_documents
from src.online_loader import (
    load_website,
    load_wikipedia,
    load_arxiv,
    load_youtube,
    load_sitemap,
)


DOCUMENT_DIR = Path(
    r"S:\AI Projects\Multi_Source_Rag\Documents"
)


def load_online_source(
    source_type: str,
    source: str
) -> List[Document]:

    if source_type == "website":
        return load_website(source)

    elif source_type == "wikipedia":
        return load_wikipedia(source)

    elif source_type == "arxiv":
        return load_arxiv(source)

    elif source_type == "youtube":
        return load_youtube(source)

    elif source_type == "sitemap":
        return load_sitemap(source)

    else:
        raise ValueError(
            f"Unsupported source type: {source_type}"
        )


def collect_documents(
    online_sources: Optional[List[dict]] = None
) -> List[Document]:

    documents = []

    # 1. Load offline documents
    offline_docs = load_all_documents(str(DOCUMENT_DIR))

    documents.extend(offline_docs)

    print(f"[INFO] Offline documents: {len(offline_docs)}")

    # 2. Load online documents
    if online_sources:

        for item in online_sources:

            try:
                source_type = item["source_type"]
                source = item["source"]

                loaded_docs = load_online_source(
                    source_type,
                    source
                )

                # Add source information to metadata
                for doc in loaded_docs:
                    doc.metadata["source_type"] = source_type

                documents.extend(loaded_docs)

                print(
                    f"[INFO] {source_type}: "
                    f"{len(loaded_docs)} documents loaded"
                )

            except Exception as e:
                print(f"[ERROR] Online loading failed: {e}")

    print(f"[INFO] Total documents: {len(documents)}")

    return documents
