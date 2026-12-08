
from langchain_community.document_loaders import (
    PyMuPDFLoader,
    CSVLoader,
    TextLoader,
    Docx2txtLoader,
    UnstructuredExcelLoader,
    JSONLoader,
)

from pathlib import Path
from typing import List
from langchain_core.documents import Document


DOCUMENT_DIR = Path(
    r"S:\AI Projects\Multi_Source_Rag\Documents"
)


# Common metadata for every file
def add_common_metadata(
    documents: List[Document],
    file: Path
):

    stat = file.stat()

    for doc in documents:
        doc.metadata.update({
            "file_name": file.name,
            "file_type": file.suffix.lower().replace(".", ""),
            "file_size_bytes": stat.st_size,
            "modified_date": stat.st_mtime,
            "source_type": "offline",
        })

    return documents


def load_all_documents(
    data_dir: str = str(DOCUMENT_DIR)
) -> List[Document]:

    data_path = Path(data_dir).resolve()

    documents = []

    # PDF Loader
    for file in data_path.glob("**/*.pdf"):
        try:
            loaded = PyMuPDFLoader(str(file)).load()

            # Add common metadata
            add_common_metadata(loaded, file)

            # Add PDF-specific metadata
            total_pages = len(loaded)

            for doc in loaded:
                doc.metadata["total_pages"] = total_pages

                # Convert zero-based page to normal page number
                doc.metadata["page_number"] = (
                    doc.metadata.get("page", 0) + 1
                )

            documents.extend(loaded)

        except Exception as e:
            print(f"PDF Error: {e}")

    # CSV Loader
    for file in data_path.glob("**/*.csv"):
        try:
            loaded = CSVLoader(str(file)).load()

            add_common_metadata(loaded, file)

            documents.extend(loaded)

        except Exception as e:
            print(f"CSV Error: {e}")

    # TXT Loader
    for file in data_path.glob("**/*.txt"):
        try:
            loaded = TextLoader(str(file)).load()

            add_common_metadata(loaded, file)

            documents.extend(loaded)

        except Exception as e:
            print(f"TXT Error: {e}")

    # DOCX Loader
    for file in data_path.glob("**/*.docx"):
        try:
            loaded = Docx2txtLoader(str(file)).load()

            add_common_metadata(loaded, file)

            documents.extend(loaded)

        except Exception as e:
            print(f"DOCX Error: {e}")

    # JSON Loader
    for file in data_path.glob("**/*.json"):
        try:
            loaded = JSONLoader(
                str(file),
                jq_schema=".",
                text_content=False
            ).load()

            add_common_metadata(loaded, file)

            documents.extend(loaded)

        except Exception as e:
            print(f"JSON Error: {e}")

    return documents
