from ui.layout import configure_page, render_header, render_footer
from ui.sidebar import render_sidebar
from ui.chat import render_chat, handle_user_input
from ui.documents import render_documents
from ui.state import initialize_session

def main():
    configure_page()
    initialize_session()
    render_header()
    render_sidebar()

    documents_column = render_chat()
    render_documents(documents_column)

    handle_user_input()
    render_footer()


if __name__ == "__main__":
    main()