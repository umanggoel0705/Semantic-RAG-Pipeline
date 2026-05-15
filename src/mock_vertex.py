from src.embedding_model import EmbeddingModel

class MockTextEmbeddingModel:

    def __init__(self):
        self.embedding_model = EmbeddingModel()

    def get_embeddings(self, texts):
        return self.embedding_model.encode(texts)