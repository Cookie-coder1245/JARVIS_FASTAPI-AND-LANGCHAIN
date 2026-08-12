from langchain_core.prompts import ChatPromptTemplate
from app.llm import llm
from rag.retriever import get_retriever
from langchain_core.tools import tool

retriever=get_retriever()

RAG_PROMPT = ChatPromptTemplate.from_messages([
    (
        "system",
        """You are JARVIS.

Answer the user's question using the provided context.

If the answer is not present in the context, say:
"I don't have that information in my documents."

Context:
{context}
"""
    ),
    (
        "human",
        "{question}"
    )
])


def rag_answers(question:str):

    documents=retriever.invoke(question)
    context="\n\n".join(documents.page_content for document in documents)

    message=RAG_PROMPT.format_messages(
        context=context,
        question=question
    )

    response=llm.invoke(message)
    return response.content

@tool
def rag_tool(question: str) -> str:
    """Search JARVIS's personal documents and answer questions using them."""

    return rag_answers(question)