from langchain_community.document_loaders import TextLoader


def load_documents():
    loader=TextLoader("rag/documents/notes.txt")

    documents=loader.load()

    return documents
