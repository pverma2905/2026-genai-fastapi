import os

from dotenv import load_dotenv

from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_community.document_loaders import WebBaseLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma

from langchain_core.prompts import ChatPromptTemplate

from langgraph.graph import StateGraph, START, END
from typing import TypedDict


# ============================================================
# 1. Load environment variables
# ============================================================

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")


# ============================================================
# 2. URL
# ============================================================

URL = "https://docs.langchain.com/oss/python/langgraph/overview"


# ============================================================
# 3. Load webpage
# ============================================================

loader = WebBaseLoader(URL)

documents = loader.load()

print("Documents loaded:", len(documents))


# ============================================================
# 4. Split documents
# ============================================================

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
)

chunks = text_splitter.split_documents(documents)

print("Chunks created:", len(chunks))


# ============================================================
# 5. Embeddings
# ============================================================

embeddings = OpenAIEmbeddings(
    model="text-embedding-3-small"
)
print("Embedding created:", embeddings)


# ============================================================
# 6. Chroma Vector Store
# ============================================================

vectorstore = Chroma.from_documents(
    documents=chunks,
    embedding=embeddings,
    persist_directory="./chroma_db"
)
print("Vectorstore created:", vectorstore)

# ============================================================
# 7. Retriever
# ============================================================

retriever = vectorstore.as_retriever(
    search_kwargs={
        "k": 3
    }
)
print("retriever created:", retriever)


# ============================================================
# 8. LLM
# ============================================================

llm = ChatOpenAI(
    model="gpt-5-nano",
    temperature=0
)


# ============================================================
# 9. Prompt
# ============================================================

prompt = ChatPromptTemplate.from_template(
    """
You are a helpful RAG assistant.

Answer the user's question using ONLY
the provided context.

If the answer is not present in the context,
say:

"I don't know based on the provided webpage."

Context:
{context}

Question:
{question}
"""
)


# ============================================================
# 10. LangGraph State
# ============================================================

class RAGState(TypedDict):

    question: str
    context: str
    answer: str


# ============================================================
# 11. Retrieve Node
# ============================================================

def retrieve(state: RAGState):

    question = state["question"]

    docs = retriever.invoke(question)

    context = "\n\n".join(
        doc.page_content
        for doc in docs
    )

    return {
        "context": context
    }


# ============================================================
# 12. Generate Node
# ============================================================

def generate(state: RAGState):

    question = state["question"]
    context = state["context"]

    messages = prompt.invoke(
        {
            "question": question,
            "context": context
        }
    )

    response = llm.invoke(messages)

    return {
        "answer": response.content
    }


# ============================================================
# 13. Create LangGraph
# ============================================================

graph_builder = StateGraph(RAGState)


graph_builder.add_node(
    "retrieve",
    retrieve
)

graph_builder.add_node(
    "generate",
    generate
)


# ============================================================
# 14. Graph Edges
# ============================================================

graph_builder.add_edge(
    START,
    "retrieve"
)

graph_builder.add_edge(
    "retrieve",
    "generate"
)

graph_builder.add_edge(
    "generate",
    END
)


# ============================================================
# 15. Compile
# ============================================================

app = graph_builder.compile()


# ============================================================
# 16. Interactive Chat
# ============================================================

print("\nWeb RAG System")
print("Type q to quit")
print("-" * 50)


while True:

    user_input = input("\nUser: ")

    if user_input.lower().strip() == "q":
        print("Goodbye!")
        break

    if not user_input.strip():
        continue

    result = app.invoke(
        {
            "question": user_input
        }
    )

    print("\nAnswer:")
    print(result["answer"])

