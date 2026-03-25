def format_docs(docs):
    formatted = []

    for i, doc in enumerate(docs, 1):
        header = f"[Fragmento {i}]"

        if doc.metadata:
            source = doc.metadata.get("source")
            page = doc.metadata.get("page")

            if source:
                source = source.split("\\")[-1]
                header += f" - Fuente: {source}"

            if page:
                header += f" - Página: {page}"

        content = doc.page_content.strip()
        formatted.append(f"{header}\n{content}\n")

    return "\n\n".join(formatted)