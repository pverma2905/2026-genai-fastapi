from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import Chroma

from .config import OPENAI_API_KEY


embeddings = OpenAIEmbeddings(
    model="text-embedding-3-small",
    api_key=OPENAI_API_KEY
)


vector_db = Chroma(
    persist_directory="chroma_db",
    embedding_function=embeddings
)


retriever = vector_db.as_retriever(
    search_kwargs={"k": 5}
)


def search_leave(query: str):

    return retriever.invoke(query)