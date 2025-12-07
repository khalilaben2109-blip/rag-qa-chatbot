import fitz
def read_file(path: str):
    if path.lower().endswith(".pdf"):
        doc = fitz.open(path)
        return "\n".join([page.get_text() for page in doc])
    with open(path, "r", encoding="utf-8") as f:
        return f.read()
