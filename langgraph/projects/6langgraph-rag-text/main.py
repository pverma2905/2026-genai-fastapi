import os

from dotenv import load_dotenv

from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma

from langchain_core.messages import SystemMessage, HumanMessage

from langgraph.graph import StateGraph, START, END

from typing import TypedDict


# Load environment variables
load_dotenv()


# --------------------------------------------------
# 1. Load text file
# --------------------------------------------------

loader = TextLoader(
    "data/leave_records.txt",
    encoding="utf-8"
)

documents = loader.load()

print("Documents loaded:", len(documents))


# --------------------------------------------------
# 2. Split documents
# --------------------------------------------------

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)

chunks = text_splitter.split_documents(documents)

print("Chunks created:", len(chunks))


# --------------------------------------------------
# 3. Embeddings
# --------------------------------------------------

embeddings = OpenAIEmbeddings(
    model="text-embedding-3-small"
)


# --------------------------------------------------
# 4. Chroma
# --------------------------------------------------

vectorstore = Chroma.from_documents(
    documents=chunks,
    embedding=embeddings,
    persist_directory="./chroma_db"
)

print("Vectorstore created")


# --------------------------------------------------
# 5. Retriever
# --------------------------------------------------

retriever = vectorstore.as_retriever(
    search_kwargs={
        "k": 3
    }
)


# --------------------------------------------------
# 6. LLM
# --------------------------------------------------

llm = ChatOpenAI(
    model="gpt-5-nano",
    temperature=0
)


# --------------------------------------------------
# 7. LangGraph State
# --------------------------------------------------

class RAGState(TypedDict):
    question: str
    context: str
    answer: str


# --------------------------------------------------
# 8. Retrieve Node
# --------------------------------------------------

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


# --------------------------------------------------
# 9. Generate Node
# --------------------------------------------------

def generate(state: RAGState):

    question = state["question"]
    context = state["context"]

    messages = [

        SystemMessage(
            content="""
            You are a Leave Management RAG Assistant.

            Answer the user's question using ONLY
            the provided leave records.

            Do not make up information.

            If the information is not available
            in the context, say:

            "I don't know based on the provided leave records."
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


# --------------------------------------------------
# 10. Create Graph
# --------------------------------------------------

graph_builder = StateGraph(RAGState)


graph_builder.add_node(
    "retrieve",
    retrieve
)

graph_builder.add_node(
    "generate",
    generate
)


# --------------------------------------------------
# 11. Edges
# --------------------------------------------------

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


# --------------------------------------------------
# 12. Compile
# --------------------------------------------------

app = graph_builder.compile()


# --------------------------------------------------
# 13. Chat
# --------------------------------------------------

print("\nLeave Management RAG")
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