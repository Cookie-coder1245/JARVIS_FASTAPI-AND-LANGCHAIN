from langchain_huggingface import HuggingFaceEmbeddings
from splitter import split_documents


# Create embedding model
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)



chunks = split_documents()


# Convert chunks into vectors
vectors = embeddings.embed_documents(
    [chunk.page_content for chunk in chunks]
)

