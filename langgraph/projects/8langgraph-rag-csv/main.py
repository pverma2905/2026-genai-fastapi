import os

from dotenv import load_dotenv

from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_community.document_loaders import CSVLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma

from langchain_core.messages import SystemMessage, HumanMessage

from langgraph.graph import StateGraph, START, END

from typing import TypedDict


# ==================================================
# 1. Load environment variables
# ==================================================

load_dotenv()


# ==================================================
# 2. Load CSV
# ==================================================

loader = CSVLoader(
    file_path="data/leave_records.csv"
)

documents = loader.load()

print("CSV records loaded:", len(documents))


# ==================================================
# 3. Split documents
# ==================================================

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)

chunks = text_splitter.split_documents(documents)

print("Chunks created:", len(chunks))


# ==================================================
# 4. Embeddings
# ==================================================

embeddings = OpenAIEmbeddings(
    model="text-embedding-3-small"
)


# ==================================================
# 5. Chroma Vector Store
# ==================================================

vectorstore = Chroma.from_documents(
    documents=chunks,
    embedding=embeddings,
    persist_directory="./chroma_db"
)

print("Vectorstore created")


# ==================================================
# 6. Retriever
# ==================================================

retriever = vectorstore.as_retriever(
    search_kwargs={
        "k": 3
    }
)


# ==================================================
# 7. LLM
# ==================================================

llm = ChatOpenAI(
    model="gpt-5-nano",
    temperature=0
)


# ==================================================
# 8. LangGraph State
# ==================================================

class RAGState(TypedDict):
    question: str
    context: str
    answer: str


# ==================================================
# 9. Retrieve Node
# ==================================================

def retrieve(state: RAGState):

    question = state["question"]

    print("\n[Retrieve Node]")

    docs = retriever.invoke(question)

    context = "\n\n".join(
        doc.page_content
        for doc in docs
    )

    return {
        "context": context
    }


# ==================================================
# 10. Generate Node
# ==================================================

def generate(state: RAGState):

    question = state["question"]
    context = state["context"]

    print("[Generate Node]")

    messages = [

        SystemMessage(
            content="""
You are a Leave Management RAG Assistant.

Answer the user's question using ONLY
the provided CSV leave records.

Do not make up information.

If the information is not available
in the context, say:

"I don't know based on the provided leave records."

Give a clear and concise answer.
"""
        ),

        HumanMessage(
            content=f"""
Leave Records:

{context}

Question:

{question}
"""
        )
    ]

    response = llm.invoke(messages)

    return {
        "answer": response.content
    }


# ==================================================
# 11. Create Graph
# ==================================================

graph_builder = StateGraph(RAGState)


graph_builder.add_node(
    "retrieve",
    retrieve
)

graph_builder.add_node(
    "generate",
    generate
)


# ==================================================
# 12. Graph Edges
# ==================================================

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


# ==================================================
# 13. Compile
# ==================================================

app = graph_builder.compile()


# ==================================================
# 14. Chat
# ==================================================

print("\n====================================")
print("       Leave Management RAG")
print("====================================")
print("Ask questions about student leaves")
print("Type q to quit")
print("------------------------------------")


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