import os
import streamlit as st


def render_documents(column):
    with column:
        st.markdown(
            '<div class="section-title"><span class="icon">📄</span> Fuentes Consultadas</div>',
            unsafe_allow_html=True,
        )

        if not st.session_state.messages:
            _render_empty_docs()
            return

        last_message = st.session_state.messages[-1]

        if last_message["role"] == "assistant" and "docs" in last_message:
            docs = last_message["docs"]

            if docs:
                for doc in docs:
                    nombre_archivo = os.path.basename(doc["fuente"])
                    with st.expander(
                        f"📄 Fragmento {doc['fragmento']} — {nombre_archivo}",
                        expanded=False,
                    ):
                        st.markdown(f"**Fuente:** {nombre_archivo}")
                        st.markdown(f"**Página:** {doc['pagina']}")
                        st.text(doc["contenido"])
            else:
                st.info("No se encontraron documentos relevantes para esta consulta.")


def _render_empty_docs():
    st.markdown(
        """
    <div style="text-align: center; padding: 2rem 1rem; color: #64748b;">
        <div style="font-size: 2.5rem; margin-bottom: 0.75rem;">📋</div>
        <p style="font-size: 0.85rem; line-height: 1.6;">
            Los documentos fuente aparecerán aquí después de realizar una consulta.
        </p>
    </div>
    """,
        unsafe_allow_html=True,
    )
