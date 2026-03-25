import streamlit as st


def load_css():
    st.markdown(
        """
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

        :root {
            --primary: #1a365d;
            --primary-light: #2a4a7f;
            --primary-lighter: #3b5998;
            --accent: #c9a227;
            --accent-light: #dbb940;
            --bg-dark: #0f172a;
            --bg-card: #1e293b;
            --bg-card-hover: #263548;
            --text-primary: #f1f5f9;
            --text-secondary: #94a3b8;
            --text-muted: #64748b;
            --border: #334155;
            --border-light: #475569;
            --success: #10b981;
            --shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.3), 0 2px 4px -2px rgba(0, 0, 0, 0.2);
            --shadow-lg: 0 10px 15px -3px rgba(0, 0, 0, 0.4), 0 4px 6px -4px rgba(0, 0, 0, 0.3);
        }

        * {
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
        }

        .stApp {
            background: linear-gradient(135deg, #0f172a 0%, #1a2744 50%, #0f172a 100%);
        }

        /* Main header */
        .main-header {
            background: linear-gradient(135deg, var(--primary) 0%, var(--primary-light) 100%);
            padding: 2rem 2.5rem;
            border-radius: 16px;
            margin-bottom: 1.5rem;
            box-shadow: var(--shadow-lg);
            border: 1px solid var(--border);
            position: relative;
            overflow: hidden;
        }

        .main-header::before {
            content: '';
            position: absolute;
            top: 0;
            right: 0;
            width: 300px;
            height: 100%;
            background: linear-gradient(90deg, transparent, rgba(201, 162, 39, 0.08));
            pointer-events: none;
        }

        .main-header h1 {
            color: var(--text-primary);
            font-size: 2rem;
            font-weight: 700;
            margin: 0 0 0.5rem 0;
            letter-spacing: -0.02em;
        }

        .main-header .subtitle {
            color: var(--accent);
            font-size: 0.95rem;
            font-weight: 500;
            margin: 0;
        }

        .main-header .description {
            color: var(--text-secondary);
            font-size: 0.85rem;
            margin: 0.75rem 0 0 0;
            line-height: 1.6;
        }

        /* Sidebar styling */
        section[data-testid="stSidebar"] {
            background: linear-gradient(180deg, #0f172a 0%, #162033 100%);
            border-right: 1px solid var(--border);
        }

        section[data-testid="stSidebar"] .stMarkdown h3 {
            color: var(--text-primary);
            font-weight: 600;
            font-size: 1rem;
            border-bottom: 2px solid var(--accent);
            padding-bottom: 0.5rem;
            margin-bottom: 1rem;
        }

        /* Info cards */
        .info-card {
            background: var(--bg-card);
            border: 1px solid var(--border);
            border-radius: 12px;
            padding: 1rem 1.25rem;
            margin-bottom: 0.75rem;
            transition: all 0.2s ease;
        }

        .info-card:hover {
            background: var(--bg-card-hover);
            border-color: var(--border-light);
            box-shadow: var(--shadow);
        }

        .info-card .label {
            color: var(--text-muted);
            font-size: 0.75rem;
            font-weight: 500;
            text-transform: uppercase;
            letter-spacing: 0.05em;
            margin-bottom: 0.25rem;
        }

        .info-card .value {
            color: var(--text-primary);
            font-size: 0.9rem;
            font-weight: 500;
        }

        /* Chat messages */
        div[data-testid="stChatMessage"] {
            background: var(--bg-card);
            border: 1px solid var(--border);
            border-radius: 12px;
            padding: 1rem 1.25rem;
            margin-bottom: 0.75rem;
            box-shadow: var(--shadow);
        }

        div[data-testid="stChatMessage"][data-testid*="user"] {
            border-left: 3px solid var(--accent);
        }

        div[data-testid="stChatMessage"][data-testid*="assistant"] {
            border-left: 3px solid var(--primary-lighter);
        }

        /* Chat message content responsiveness */
        div[data-testid="stChatMessage"] p {
            word-wrap: break-word;
            overflow-wrap: break-word;
            line-height: 1.7;
        }

        div[data-testid="stChatMessage"] table {
            display: block;
            width: 100%;
            overflow-x: auto;
            border-collapse: collapse;
            font-size: 0.8rem;
        }

        div[data-testid="stChatMessage"] table th,
        div[data-testid="stChatMessage"] table td {
            padding: 0.4rem 0.6rem;
            border: 1px solid var(--border);
            word-wrap: break-word;
            overflow-wrap: break-word;
            max-width: 200px;
        }

        div[data-testid="stChatMessage"] code {
            word-wrap: break-word;
            overflow-wrap: break-word;
            white-space: pre-wrap;
            font-size: 0.8rem;
        }

        div[data-testid="stChatMessage"] pre {
            overflow-x: auto;
            max-width: 100%;
            padding: 0.75rem;
            background: rgba(15, 23, 42, 0.5);
            border-radius: 6px;
        }

        div[data-testid="stChatMessage"] pre code {
            display: block;
            overflow-x: auto;
        }

        div[data-testid="stChatMessage"] ul,
        div[data-testid="stChatMessage"] ol {
            padding-left: 1.5rem;
        }

        div[data-testid="stChatMessage"] li {
            word-wrap: break-word;
            overflow-wrap: break-word;
        }

        div[data-testid="stChatMessage"] img {
            max-width: 100%;
            height: auto;
        }

        @media (max-width: 768px) {
            div[data-testid="stChatMessage"] {
                padding: 0.75rem 0.85rem;
            }

            div[data-testid="stChatMessage"] p {
                font-size: 0.85rem;
            }

            div[data-testid="stChatMessage"] table {
                font-size: 0.7rem;
            }

            div[data-testid="stChatMessage"] table th,
            div[data-testid="stChatMessage"] table td {
                padding: 0.3rem 0.4rem;
                max-width: 120px;
            }

            div[data-testid="stChatMessage"] pre {
                padding: 0.5rem;
                font-size: 0.75rem;
            }

            div[data-testid="stChatMessage"] code {
                font-size: 0.75rem;
            }
        }

        /* Chat input */
        div[data-testid="stChatInput"] {
            background: var(--bg-card);
            border: 1px solid var(--border);
            border-radius: 12px;
            box-shadow: var(--shadow);
        }

        div[data-testid="stChatInput"] textarea {
            color: var(--text-primary) !important;
            background: transparent !important;
        }

        div[data-testid="stChatInput"] textarea::placeholder {
            color: var(--text-muted) !important;
        }

        /* Buttons */
        .stButton button {
            background: linear-gradient(135deg, var(--primary) 0%, var(--primary-light) 100%);
            color: var(--text-primary);
            border: 1px solid var(--border);
            border-radius: 8px;
            padding: 0.5rem 1.25rem;
            font-weight: 500;
            font-size: 0.875rem;
            transition: all 0.2s ease;
            box-shadow: var(--shadow);
        }

        .stButton button:hover {
            background: linear-gradient(135deg, var(--primary-light) 0%, var(--primary-lighter) 100%);
            border-color: var(--border-light);
            box-shadow: var(--shadow-lg);
            transform: translateY(-1px);
        }

        .stButton button[kind="primary"] {
            background: linear-gradient(135deg, var(--accent) 0%, var(--accent-light) 100%);
            color: var(--bg-dark);
            font-weight: 600;
        }

        /* Expanders */
        .streamlit-expanderHeader {
            background: var(--bg-card);
            border: 1px solid var(--border);
            border-radius: 8px;
            color: var(--text-primary);
            font-weight: 500;
        }

        .streamlit-expanderHeader:hover {
            background: var(--bg-card-hover);
        }

        .streamlit-expanderContent {
            background: rgba(30, 41, 59, 0.5);
            border: 1px solid var(--border);
            border-top: none;
            border-radius: 0 0 8px 8px;
        }

        /* Document cards */
        .doc-card {
            background: var(--bg-card);
            border: 1px solid var(--border);
            border-radius: 10px;
            padding: 1rem 1.25rem;
            margin-bottom: 0.75rem;
            transition: all 0.2s ease;
        }

        .doc-card:hover {
            border-color: var(--border-light);
            box-shadow: var(--shadow);
        }

        .doc-card .doc-meta {
            display: flex;
            gap: 1rem;
            margin-bottom: 0.5rem;
        }

        .doc-card .doc-tag {
            background: rgba(201, 162, 39, 0.15);
            color: var(--accent);
            padding: 0.15rem 0.6rem;
            border-radius: 4px;
            font-size: 0.75rem;
            font-weight: 500;
        }

        .doc-card .doc-tag.source {
            background: rgba(59, 89, 152, 0.2);
            color: var(--primary-lighter);
        }

        .doc-card .doc-content {
            color: var(--text-secondary);
            font-size: 0.85rem;
            line-height: 1.7;
            margin-top: 0.75rem;
            padding: 0.75rem;
            background: rgba(15, 23, 42, 0.4);
            border-radius: 6px;
            border-left: 3px solid var(--primary-lighter);
        }

        /* Footer */
        .footer {
            text-align: center;
            color: var(--text-muted);
            font-size: 0.8rem;
            padding: 1.5rem 0 0.5rem 0;
            border-top: 1px solid var(--border);
            margin-top: 2rem;
        }

        .footer span {
            color: var(--accent);
        }

        /* Spinner */
        .stSpinner {
            color: var(--accent) !important;
        }

        /* Scrollbar */
        ::-webkit-scrollbar {
            width: 6px;
        }

        ::-webkit-scrollbar-track {
            background: var(--bg-dark);
        }

        ::-webkit-scrollbar-thumb {
            background: var(--border);
            border-radius: 3px;
        }

        ::-webkit-scrollbar-thumb:hover {
            background: var(--border-light);
        }

        /* Section titles */
        .section-title {
            color: var(--text-primary);
            font-size: 1rem;
            font-weight: 600;
            margin-bottom: 1rem;
            display: flex;
            align-items: center;
            gap: 0.5rem;
        }

        .section-title .icon {
            color: var(--accent);
        }

        /* Divider */
        hr {
            border: none;
            border-top: 1px solid var(--border);
            margin: 1rem 0;
        }

        /* Alert/Info boxes */
        .stAlert {
            background: var(--bg-card);
            border: 1px solid var(--border);
            border-radius: 8px;
            color: var(--text-secondary);
        }

        /* ========== RESPONSIVE ========== */

        /* Tablet */
        @media (max-width: 1024px) {
            .main-header {
                padding: 1.5rem 1.75rem;
                border-radius: 12px;
            }

            .main-header h1 {
                font-size: 1.6rem;
            }

            .main-header::before {
                width: 200px;
            }

            .doc-card .doc-meta {
                flex-wrap: wrap;
                gap: 0.5rem;
            }
        }

        /* Mobile */
        @media (max-width: 768px) {
            .main-header {
                padding: 1.25rem 1rem;
                border-radius: 10px;
                margin-bottom: 1rem;
            }

            .main-header h1 {
                font-size: 1.35rem;
            }

            .main-header .subtitle {
                font-size: 0.85rem;
            }

            .main-header .description {
                font-size: 0.8rem;
            }

            .main-header::before {
                display: none;
            }

            .section-title {
                font-size: 0.9rem;
            }

            .info-card {
                padding: 0.75rem 1rem;
                border-radius: 8px;
            }

            .info-card .label {
                font-size: 0.7rem;
            }

            .info-card .value {
                font-size: 0.8rem;
            }

            .doc-card .doc-meta {
                flex-wrap: wrap;
                gap: 0.4rem;
            }

            .doc-card .doc-tag {
                font-size: 0.7rem;
                padding: 0.1rem 0.5rem;
            }

            .doc-card .doc-content {
                font-size: 0.8rem;
                padding: 0.6rem;
            }

            .footer {
                font-size: 0.75rem;
                padding: 1rem 0 0.25rem 0;
            }

            div[data-testid="stChatMessage"] {
                padding: 0.75rem 1rem;
                border-radius: 10px;
            }

            .stButton button {
                font-size: 0.8rem;
                padding: 0.45rem 1rem;
            }
        }

        /* Small mobile */
        @media (max-width: 480px) {
            .main-header {
                padding: 1rem 0.75rem;
            }

            .main-header h1 {
                font-size: 1.15rem;
            }

            .main-header .subtitle {
                font-size: 0.8rem;
            }

            .main-header .description {
                font-size: 0.75rem;
            }

            .info-card {
                padding: 0.6rem 0.75rem;
            }

            .doc-card {
                padding: 0.75rem;
            }
        }

        /* Prevent overflow globally */
        .block-container {
            overflow-x: hidden;
        }

        div[data-testid="stChatMessage"] p,
        .doc-content,
        .main-header .description {
            word-wrap: break-word;
            overflow-wrap: break-word;
        }

        /* Welcome screen */
        .welcome-container {
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            text-align: center;
            padding: 3rem 1.5rem;
            color: #94a3b8;
        }

        .welcome-icon {
            font-size: 3rem;
            margin-bottom: 1rem;
        }

        .welcome-title {
            color: #f1f5f9;
            font-weight: 600;
            margin: 0 0 0.75rem 0;
            font-size: 1.3rem;
            width: 100%;
            text-align: center;
        }

        .welcome-desc {
            font-size: 0.9rem;
            line-height: 1.7;
            max-width: 400px;
            width: 100%;
            margin: 0 auto;
            text-align: center;
        }

        .welcome-suggestions {
            margin-top: 1.5rem;
            display: flex;
            flex-direction: column;
            gap: 0.5rem;
            align-items: center;
            justify-content: center;
            width: 100%;
        }

        .suggestion-item {
            background: rgba(30, 41, 59, 0.8);
            border: 1px solid #334155;
            border-radius: 8px;
            padding: 0.6rem 1rem;
            font-size: 0.85rem;
            color: #c9a227;
            width: 100%;
            max-width: 400px;
            word-wrap: break-word;
            overflow-wrap: break-word;
            box-sizing: border-box;
            text-align: center;
        }

        @media (max-width: 768px) {
            .welcome-container {
                padding: 2rem 1rem;
            }

            .welcome-icon {
                font-size: 2.5rem;
            }

            .welcome-title {
                font-size: 1.1rem;
            }

            .welcome-desc {
                font-size: 0.8rem;
            }

            .suggestion-item {
                font-size: 0.78rem;
                padding: 0.5rem 0.75rem;
            }
        }

        @media (max-width: 480px) {
            .welcome-container {
                padding: 1.5rem 0.75rem;
            }

            .welcome-icon {
                font-size: 2rem;
            }

            .welcome-title {
                font-size: 1rem;
            }

            .welcome-desc {
                font-size: 0.75rem;
            }

            .suggestion-item {
                font-size: 0.72rem;
                padding: 0.4rem 0.6rem;
                max-width: 100%;
            }
        }
    </style>
    """,
        unsafe_allow_html=True,
    )


def configure_page():
    st.set_page_config(
        page_title="Asistente Legal RAG",
        page_icon="⚖️",
        layout="wide",
        initial_sidebar_state="expanded",
    )
    load_css()


def render_header():
    st.markdown(
        """
    <div class="main-header">
        <h1>⚖️ Asistente Legal</h1>
        <p class="subtitle">Sistema RAG para Contratos de Arrendamiento</p>
        <p class="description">
            Inteligencia artificial especializada en legislación de arrendamientos.
            Potenciado por ChromaDB y modelos de lenguaje avanzados.
        </p>
    </div>
    """,
        unsafe_allow_html=True,
    )


def render_footer():
    st.markdown(
        """
    <div class="footer">
        Desarrollado con <span>ChromaDB</span> · MMR Retriever · Modelos LLM avanzados
    </div>
    """,
        unsafe_allow_html=True,
    )
