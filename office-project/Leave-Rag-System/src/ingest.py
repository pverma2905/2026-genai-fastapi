## Reads Word files and stores embeddings into Chroma.
from docx import Document
from langchain_core.documents import Document as LCDocument
from langchain_text_splitters import RecursiveCharacterTextSplitter

from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import Chroma


def load_docx(path):

    doc = Document(path)

    text = ""

    for para in doc.paragraphs:
        text += para.text + "\n"


    return [
        LCDocument(
            page_content=text,
            metadata={
                "source":path
            }
        )
    ]



files=[
    "../data/StudentLeaveRecords.docx",
    "../data/leave_policy.docx"
]


documents=[]


for file in files:
    documents.extend(load_docx(file))


splitter=RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)


chunks=splitter.split_documents(documents)



embeddings=OpenAIEmbeddings(
    model="text-embedding-3-small"
)


db=Chroma.from_documents(
    documents=chunks,
    embedding=embeddings,
    persist_directory="../chroma_db"
)


db.persist()


print("Vector DB Created")