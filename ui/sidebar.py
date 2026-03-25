import streamlit as st
from services.service import get_retriever_info
from ui.state import clear_chat


def render_sidebar():
    with st.sidebar:
        st.markdown("### ⚙️ Panel de Control")
        st.markdown("---")

        retriever_info = get_retriever_info()

        st.markdown(
            """
        <div class="info-card">
            <div class="label">Motor de Búsqueda</div>
            <div class="value">🔍 {tipo}</div>
        </div>
        """.format(tipo=retriever_info["tipo"]),
            unsafe_allow_html=True,
        )

        st.markdown(
            """
        <div class="info-card">
            <div class="label">Modelo de Consultas</div>
            <div class="value">🧠 llama-3.3-70b-versatile</div>
        </div>
        """,
            unsafe_allow_html=True,
        )

        st.markdown(
            """
        <div class="info-card">
            <div class="label">Modelo de Respuestas</div>
            <div class="value">🤖 openai/gpt-oss-120b</div>
        </div>
        """,
            unsafe_allow_html=True,
        )

        st.markdown(
            """
        <div class="info-card">
            <div class="label">Base de Datos</div>
            <div class="value">💾 ChromaDB Vectorial</div>
        </div>
        """,
            unsafe_allow_html=True,
        )

        st.markdown("---")

        _render_stats()

        st.markdown("---")

        if st.button(
            "🗑️ Limpiar Conversación", use_container_width=True, type="primary"
        ):
            clear_chat()


def _render_stats():
    msg_count = len(st.session_state.get("messages", []))
    user_msgs = len(
        [m for m in st.session_state.get("messages", []) if m["role"] == "user"]
    )

    st.markdown("### 📊 Estadísticas")

    col1, col2 = st.columns(2)
    with col1:
        st.metric("Mensajes", msg_count)
    with col2:
        st.metric("Consultas", user_msgs)
