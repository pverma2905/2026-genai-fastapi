import os

from dotenv import load_dotenv

from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma

from langchain_core.messages import SystemMessage, HumanMessage

from langgraph.graph import StateGraph, START, END

from typing import TypedDict


# ==================================================
# Load environment variables
# ==================================================

load_dotenv()


# ==================================================
# 1. Load PDF
# ==================================================

loader = PyPDFLoader(
    "data/leave_records.pdf"
)

documents = loader.load()

print("PDF pages loaded:", len(documents))


# ==================================================
# 2. Split PDF documents
# ==================================================

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)

chunks = text_splitter.split_documents(documents)

print("Chunks created:", len(chunks))


# ==================================================
# 3. Create embeddings
# ==================================================

embeddings = OpenAIEmbeddings(
    model="text-embedding-3-small"
)


# ==================================================
# 4. Create Chroma vector database
# ==================================================

vectorstore = Chroma.from_documents(
    documents=chunks,
    embedding=embeddings,
    persist_directory="./chroma_db"
)

print("Vectorstore created")


# ==================================================
# 5. Create retriever
# ==================================================

retriever = vectorstore.as_retriever(
    search_kwargs={
        "k": 3
    }
)


# ==================================================
# 6. Create LLM
# ==================================================

llm = ChatOpenAI(
    model="gpt-5-nano",
    temperature=0
)


# ==================================================
# 7. LangGraph State
# ==================================================

class RAGState(TypedDict):
    question: str
    context: str
    answer: str


# ==================================================
# 8. Retrieve Node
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
# 9. Generate Node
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
the information present in the provided
leave records.

Do not make up information.

If the answer cannot be found in the
provided context, respond:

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
# 10. Create LangGraph
# ==================================================

graph_builder = StateGraph(RAGState)


# Add nodes

graph_builder.add_node(
    "retrieve",
    retrieve
)

graph_builder.add_node(
    "generate",
    generate
)


# ==================================================
# 11. Define graph flow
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
# 12. Compile graph
# ==================================================

app = graph_builder.compile()


# ==================================================
# 13. Chat loop
# ==================================================

print("\n===================================")
print("      Leave Management RAG")
print("===================================")
print("Type 'q' to quit")
print("-----------------------------------")


while True:

    user_input = input("\nUser: ")

    # Remove spaces and check quit
    if user_input.lower().strip() == "q":

        print("Goodbye!")

        break

    # Ignore empty input
    if not user_input.strip():

        continue

    # Invoke LangGraph
    result = app.invoke(
        {
            "question": user_input
        }
    )

    print("\nAnswer:")
    print(result["answer"])