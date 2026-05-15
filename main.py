from src.data_loader import DataLoader
from src.embedding_model import EmbeddingModel
from src.vector_store import VectorStore
from src.retriever import Retriever
from src.query_expander import MockGenerativeModel
from src.benchmark import Benchmark

import json

# Load Data
loader = DataLoader()

text = loader.load_text("data/sample_data.txt")

chunks = loader.chunk_text(text)

# Embedding Model
embedding_model = EmbeddingModel()

embeddings = embedding_model.encode(chunks)

# Vector DB
dimension = len(embeddings[0])

vector_store = VectorStore(dimension)

vector_store.add_embeddings(
    embeddings,
    chunks
)

# Retriever
retriever = Retriever(
    embedding_model,
    vector_store
)

# Query Expander
query_expander = MockGenerativeModel()

benchmark = Benchmark()

queries = [
    "How does the system handle peak load?",
    "How are failures managed?",
    "How is latency reduced?"
]

results = benchmark.run_benchmark(
    queries,
    retriever,
    query_expander
)

benchmark.save_results(results)

print(json.dumps(
    results,
    indent=4
))