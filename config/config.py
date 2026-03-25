# Configuracion de los modelos

EMBEDDING_MODEL = "gemini-embedding-001"
QUERY_MODEL = "llama-3.3-70b-versatile"
TEMPERATURE_QUERY = 0
GENERATION_MODEL = "openai/gpt-oss-120b"
TEMPERATURE_GENERATION = 0

# Configuracion del vectorstore
CHROMA_DB_PATH = "C:\\Users\\User\\Documents\\Proyectos\\asistente_legal_RAG\\chroma_db"

# Configuracion del retriever
SEARCH_TYPE = "mmr" # Tipo de busqueda
MMR_DIVERSITY_LAMBDA = 0.7 # 0 = relevancia pura, 1 = diversidad pura
MMR_FETCH_K = 20 # Numero de documentos a recuperar
SEARCH_K = 2 # Numero de documentos a retornar

# Configuracion alternativa para retrievre hibrido
ENABLE_HYBRID_SEARCH = True # Habilitar busqueda hibrida
SIMILARITY_THRESHOLD = 0.70 # Umbral de similitud para el retriever hibrido