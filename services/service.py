import streamlit as st
from vectorstore.vectorstore import create_vectorstore
from models.models import create_query_llm, create_generation_llm
from retrievers.retrievers import create_final_retriever
from chains.chains import create_rag_chain
from config.config import *

@st.cache_resource
def initialize_rag_system():
    vectorstore = create_vectorstore()
    query_llm = create_query_llm()
    generation_llm = create_generation_llm()

    retriever = create_final_retriever(vectorstore, query_llm)
    rag_chain = create_rag_chain(retriever, generation_llm)

    return rag_chain, retriever


def query_rag(question):
    rag_chain, retriever = initialize_rag_system()

    response = rag_chain.invoke(question)
    docs = retriever.invoke(question)

    docs_info = [
        {
            "fragmento": i,
            "contenido": doc.page_content[:1000],
            "fuente": doc.metadata.get("source", "No especificada"),
            "pagina": doc.metadata.get("page", "No especificada"),
        }
        for i, doc in enumerate(docs[:SEARCH_K], 1)
    ]

    return response, docs_info


def get_retriever_info():
    return {
        "tipo": f"{SEARCH_TYPE.upper()} + MultiQuery"
                + (" + Hybrid" if ENABLE_HYBRID_SEARCH else ""),
        "documentos": SEARCH_K,
        "diversidad": MMR_DIVERSITY_LAMBDA,
        "candidatos": MMR_FETCH_K,
        "umbral": SIMILARITY_THRESHOLD if ENABLE_HYBRID_SEARCH else "N/A"
    }