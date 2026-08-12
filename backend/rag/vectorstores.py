from langchain_chroma import Chroma
from splitter import split_documents
from embedding import embeddings



def create_vectorstore():

    chunks = split_documents()

    vectorstore = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory="rag/chroma_db"
    )

    return vectorstore

def get_vectorstore():

    vectorstore = Chroma(
        persist_directory="rag/chroma_db",
        embedding_function=embeddings
    )

    return vectorstore