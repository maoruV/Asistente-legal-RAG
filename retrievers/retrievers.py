from langchain_classic.retrievers import MultiQueryRetriever, EnsembleRetriever
from langchain_core.prompts import PromptTemplate
from config.config import *
from prompts.prompts import MULTI_QUERY_PROMPT

def create_base_retriever(vectorstore):
    return vectorstore.as_retriever(
        search_type=SEARCH_TYPE,
        search_kwargs={
            "k": SEARCH_K,
            "lambda_mult": MMR_DIVERSITY_LAMBDA,
            "fetch_k": MMR_FETCH_K
        }
    )

def create_similarity_retriever(vectorstore):
    return vectorstore.as_retriever(
        search_type="similarity",
        search_kwargs={"k": SEARCH_K}
    )

def create_final_retriever(vectorstore, llm_queries):
    base = create_base_retriever(vectorstore)
    similarity = create_similarity_retriever(vectorstore)

    multi_prompt = PromptTemplate.from_template(MULTI_QUERY_PROMPT)

    mmr_multi = MultiQueryRetriever.from_llm(
        retriever=base,
        llm=llm_queries,
        prompt=multi_prompt
    )

    if ENABLE_HYBRID_SEARCH:
        return EnsembleRetriever(
            retrievers=[mmr_multi, similarity],
            weights=[0.7, 0.3],
            similarity_threshold=SIMILARITY_THRESHOLD
        )

    return mmr_multi

