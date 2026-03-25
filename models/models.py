from langchain_groq import ChatGroq
from config.config import (
    QUERY_MODEL,
    GENERATION_MODEL,
    TEMPERATURE_QUERY,
    TEMPERATURE_GENERATION
)

def create_query_llm():
    return ChatGroq(
        model=QUERY_MODEL,
        temperature=TEMPERATURE_QUERY
    )

def create_generation_llm():
    return ChatGroq(
        model=GENERATION_MODEL,
        temperature=TEMPERATURE_GENERATION
    )