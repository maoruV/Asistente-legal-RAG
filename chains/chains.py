from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
from prompts.prompts import RAG_TEMPLATE
from utils.utils import format_docs

def create_rag_chain(retriever, llm_generation):
    prompt = PromptTemplate.from_template(RAG_TEMPLATE)

    return (
        {
            "context": retriever | format_docs,
            "question": RunnablePassthrough(),
        }
        | prompt
        | llm_generation
        | StrOutputParser()
    )