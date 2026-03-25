import streamlit as st
from services.service import query_rag


def render_chat():
    col1, col2 = st.columns([3, 2])

    with col1:
        st.markdown(
            '<div class="section-title"><span class="icon">💬</span> Conversación</div>',
            unsafe_allow_html=True,
        )

        if not st.session_state.messages:
            _render_welcome()
        else:
            for message in st.session_state.messages:
                with st.chat_message(message["role"]):
                    st.markdown(message["content"])

    return col2


def _render_welcome():
    st.markdown(
        """
    <div class="welcome-container">
        <div class="welcome-icon">⚖️</div>
        <h3 class="welcome-title">Bienvenido al Asistente Legal</h3>
        <p class="welcome-desc">
            Realiza consultas sobre contratos de arrendamiento.
            El sistema buscará en la base de datos legal para proporcionarte respuestas precisas.
        </p>
        <div class="welcome-suggestions">
            <div class="suggestion-item">💡 "¿Cuáles son las causales de terminación de contrato?"</div>
            <div class="suggestion-item">💡 "¿Qué dice la ley sobre el depósito de garantía?"</div>
            <div class="suggestion-item">💡 "¿Cuánto tiempo de aviso se requiere para desalojo?"</div>
        </div>
    </div>
    """,
        unsafe_allow_html=True,
    )


def handle_user_input():
    if prompt := st.chat_input("Escribe tu consulta legal aquí..."):
        st.session_state.messages.append({"role": "user", "content": prompt})

        with st.spinner("Buscando en la base legal..."):
            response, docs = query_rag(prompt)

        st.session_state.messages.append(
            {"role": "assistant", "content": response, "docs": docs}
        )

        st.rerun()
