# Asistente Legal RAG

Sistema de **Retrieval-Augmented Generation (RAG)** especializado en **contratos de arrendamiento**. Utiliza inteligencia artificial para responder consultas legales basándose en documentos contractuales indexados en una base de datos vectorial.

## Características

- **Chat interactivo** con interfaz Streamlit para realizar consultas legales
- **Motor de recuperación híbrido** que combina:
  - **MMR (Maximal Marginal Relevance)** para diversidad en resultados
  - **MultiQuery Retriever** para expandir y mejorar las búsquedas
  - **Ensemble Retriever** para combinar múltiples estrategias de búsqueda
- **Embeddings de Google Gemini** para indexación semántica de documentos
- **Modelos LLM de Groq** para consultas y generación de respuestas
- **ChromaDB** como base de datos vectorial persistente
- **Visualización de fuentes** consultadas con fragmentos y metadatos

## Arquitectura

```
├── app.py                    # Punto de entrada principal
├── config/
│   └── config.py             # Configuración de modelos y parámetros
├── models/
│   └── models.py             # Inicialización de modelos LLM (Groq)
├── vectorstore/
│   └── vectorstore.py        # Conexión a ChromaDB + embeddings Gemini
├── retrievers/
│   └── retrievers.py         # Retriever híbrido (MMR + MultiQuery + Ensemble)
├── chains/
│   └── chains.py             # Cadena RAG con LangChain
├── prompts/
│   └── prompts.py            # Templates de prompts especializados
├── services/
│   └── service.py            # Lógica de negocio y orquestación
├── ui/
│   ├── layout.py             # Estilos CSS y configuración de página
│   ├── chat.py               # Componente de chat
│   ├── documents.py          # Panel de fuentes consultadas
│   ├── sidebar.py            # Panel de control lateral
│   └── state.py              # Gestión de estado de sesión
└── utils/
    └── utils.py              # Utilidades de formateo
```

## Requisitos previos

- **Python 3.11+**
- Cuenta de **[Groq](https://console.groq.com/)** (API key gratuita)
- Cuenta de **[Google AI](https://aistudio.google.com/)** (API key para Gemini embeddings)

## Instalación

### 1. Clonar el repositorio

```bash
git clone https://github.com/tu-usuario/asistente_legal_RAG.git
cd asistente_legal_RAG
```

### 2. Crear entorno virtual

```bash
python -m venv venv
```

### 3. Activar el entorno virtual

**Windows:**
```bash
venv\Scripts\activate
```

**macOS / Linux:**
```bash
source venv/bin/activate
```

### 4. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 5. Configurar variables de entorno

Crea un archivo `.env` en la raíz del proyecto:

```env
GROQ_API_KEY=tu_api_key_de_groq
GOOGLE_API_KEY=tu_api_key_de_google_ai
```

### 6. Ejecutar la aplicación

```bash
streamlit run app.py
```

La aplicación se abrirá en `http://localhost:8501`.

## Configuración

Los parámetros del sistema se encuentran en `config/config.py`:

| Parámetro | Valor por defecto | Descripción |
|---|---|---|
| `EMBEDDING_MODEL` | `gemini-embedding-001` | Modelo de embeddings (Google) |
| `QUERY_MODEL` | `llama-3.3-70b-versatile` | Modelo para expansión de consultas (Groq) |
| `GENERATION_MODEL` | `openai/gpt-oss-120b` | Modelo para generación de respuestas (Groq) |
| `SEARCH_TYPE` | `mmr` | Tipo de búsqueda del retriever |
| `SEARCH_K` | `2` | Documentos retornados por consulta |
| `MMR_FETCH_K` | `20` | Candidatos recuperados antes de MMR |
| `MMR_DIVERSITY_LAMBDA` | `0.7` | Balance relevancia/diversidad |
| `ENABLE_HYBRID_SEARCH` | `True` | Habilitar búsqueda híbrida |
| `SIMILARITY_THRESHOLD` | `0.70` | Umbral de similitud para filtrado |

## Dependencias principales

| Paquete | Uso |
|---|---|
| `streamlit` | Interfaz web |
| `langchain` | Framework RAG y orquestación |
| `langchain-groq` | Integración con modelos Groq |
| `langchain-google-genai` | Integración con Google Gemini |
| `langchain-chroma` | Integración con ChromaDB |
| `chromadb` | Base de datos vectorial |

## Flujo del sistema

1. El usuario ingresa una consulta en el chat
2. **MultiQueryRetriever** genera variaciones de la consulta usando el LLM de consultas
3. Se recuperan documentos usando **MMR** (relevancia + diversidad)
4. Si la búsqueda híbrida está activa, se combina con **similarity search** mediante **EnsembleRetriever**
5. Los documentos recuperados se formatean como contexto
6. El LLM de generación produce la respuesta basándose en el contexto
7. Se muestran la respuesta y las fuentes consultadas en la interfaz

## Notas

- La base de datos vectorial (`chroma_db/`) debe generarse previamente con los documentos de contratos de arrendamiento
- La configuración de `CHROMA_DB_PATH` en `config/config.py` debe ajustarse según tu sistema de archivos
- El sistema está optimizado para consultas en español sobre legislación de arrendamiento
