from pathlib import Path
from langchain_community.document_loaders import (
    TextLoader,
    PyPDFLoader,
    Docx2txtLoader
)
from rag.splitter import split_documents
from rag.vectorstores import get_vectorstore

def load_file(file_path: str):
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    extension = path.suffix.lower()

    if extension == ".txt":
        loader = TextLoader(str(path))

    elif extension == ".pdf":
        loader = PyPDFLoader(str(path))

    elif extension == ".docx":
        loader = Docx2txtLoader(str(path))

    elif extension == ".md":
        loader = TextLoader(str(path))

    else:
        raise ValueError(
            f"Unsupported file type: {extension}"
        )

    return loader.load()

def add_file_to_rag(filepath:str):
    documents=load_file(filepath)
    chunks=split_documents(documents)
    vector_store=get_vectorstore()
    vector_store.add_documents(chunks)
    return{
        "message":"file uploaded successfully to RAG"
    }



