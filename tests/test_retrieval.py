from src.embedding_model import EmbeddingModel
from src.vector_store import VectorStore
from src.retriever import Retriever

def test_retrieval_pipeline():

    chunks = [
        "The system uses auto scaling.",
        "Caching reduces latency.",
        "Replication improves fault tolerance."
    ]

    embedding_model = EmbeddingModel()

    embeddings = embedding_model.encode(chunks)

    dimension = len(embeddings[0])

    vector_store = VectorStore(dimension)

    vector_store.add_embeddings(
        embeddings,
        chunks
    )

    retriever = Retriever(
        embedding_model,
        vector_store
    )

    results = retriever.retrieve(
        "How does scaling work?"
    )

    assert len(results) == 3