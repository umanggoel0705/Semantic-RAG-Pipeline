import faiss
import numpy as np

class VectorStore:

    def __init__(self, dimension):

        self.index = faiss.IndexFlatIP(dimension)

        self.text_chunks = []

    def normalize_embeddings(self, embeddings):

        faiss.normalize_L2(embeddings)

        return embeddings

    def add_embeddings(self, embeddings, chunks):

        embeddings = np.array(
            embeddings
        ).astype("float32")

        embeddings = self.normalize_embeddings(
            embeddings
        )

        self.index.add(embeddings)

        self.text_chunks.extend(chunks)

    def search(self, query_embedding, top_k=3):

        query_embedding = np.array(
            [query_embedding]
        ).astype("float32")

        query_embedding = self.normalize_embeddings(
            query_embedding
        )

        scores, indices = self.index.search(
            query_embedding,
            top_k
        )

        results = []

        for idx in indices[0]:

            results.append(self.text_chunks[idx])

        return results