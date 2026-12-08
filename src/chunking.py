
from typing import List
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document


def get_text_splitter():

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        length_function=len,
        separators=["\n\n", "\n", " ", ""]
    )

    return splitter


def create_chunks(
    documents: List[Document]
) -> List[Document]:

    if not documents:
        return []

    splitter = get_text_splitter()

    chunks = splitter.split_documents(documents)

    print(f"[INFO] Original documents: {len(documents)}")
    print(f"[INFO] Total chunks created: {len(chunks)}")

    return chunks


