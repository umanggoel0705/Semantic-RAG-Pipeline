from src.embedding_model import EmbeddingModel

def test_embedding_generation():

    model = EmbeddingModel()

    text = ["Hello world"]

    embeddings = model.encode(text)

    assert embeddings is not None

    assert len(embeddings) == 1