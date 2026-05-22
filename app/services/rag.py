from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings, ChatOllama
from langchain_core.messages import SystemMessage, HumanMessage

EMBED_MODEL = "nomic-embed-text"
CHAT_MODEL = "llama3.2"

def ask_question(question: str) -> str:
    try:
        embeddings = OllamaEmbeddings(model=EMBED_MODEL)
        vectorstore = Chroma(persist_directory="app/db/chroma_db", embedding_function=embeddings)

        retriever = vectorstore.as_retriever(search_type="mmr", search_kwargs={"k": 10, "fetch_k": 20})
        relevant_docs = retriever.invoke(question)

        if not relevant_docs:
            return "Tidak ada data relevan di knowledge base."

        context_parts = []
        for i, doc in enumerate(relevant_docs, 1):
            meta = doc.metadata
            meta_str = ", ".join(f"{k}: {v}" for k, v in meta.items() if v)
            header = f"[Bagian {i}" + (f" | {meta_str}" if meta_str else "") + "]"
            context_parts.append(f"{header}\n{doc.page_content.strip()}")
        context = "\n\n".join(context_parts)[:6000]

        llm = ChatOllama(model=CHAT_MODEL, temperature=0.2)
        system_prompt = (
            "You are an expert document analyst. Your job is to answer questions thoroughly and accurately "
            "based ONLY on the provided document context below.\n\n"
            "Rules:\n"
            "- Answer in the same language as the question.\n"
            "- Be detailed and specific — include numbers, names, dates, and facts from the context.\n"
            "- Structure your answer clearly: use bullet points or numbered lists when listing multiple items.\n"
            "- If the answer spans multiple sections, synthesize them into a coherent response.\n"
            "- Do NOT add information that is not in the context.\n"
            "- If the context does not contain enough information to answer, say so explicitly."
        )
        messages = [
            SystemMessage(content=system_prompt),
            HumanMessage(content=f"Document context:\n{context}\n\n---\nQuestion: {question}\n\nProvide a complete and detailed answer:"),
        ]
        response = llm.invoke(messages)
        result = response.content if hasattr(response, "content") else str(response)
        return result.strip() or "Model tidak mengembalikan jawaban."

    except Exception as e:
        import traceback
        return f"ERROR:\n{str(e)}\n{traceback.format_exc()}"