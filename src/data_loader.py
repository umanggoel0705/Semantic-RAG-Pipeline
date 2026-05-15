class DataLoader:

    def load_text(self, path):
        with open(path, "r", encoding="utf-8") as f:
            return f.read()

    def chunk_text(self, text):
        chunks = text.split("\n")
        return [chunk.strip() for chunk in chunks if chunk.strip()]