from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings
from typing import List
from langchain_core.documents import Document
import chromadb

def store_embeddings(documents: List[Document]):
    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    docs = splitter.split_documents(documents)

    embeddings = OllamaEmbeddings(model="nomic-embed-text")

    # Clear old collection so stale documents from previous uploads are removed
    client = chromadb.PersistentClient(path="app/db/chroma_db")
    try:
        client.delete_collection("langchain")
    except Exception:
        pass

    vectorstore = Chroma.from_documents(docs, embeddings, persist_directory="app/db/chroma_db")
    return vectorstore