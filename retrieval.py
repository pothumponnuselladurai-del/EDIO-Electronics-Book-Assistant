
import re
import numpy as np
from rank_bm25 import BM25Okapi
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity


class HybridSearch:

    def __init__(self, chunks):
        self.chunks = chunks

        self.model = SentenceTransformer(
            "all-MiniLM-L6-v2"
        )

        self.texts = [
            chunk["text"] for chunk in chunks
        ]

        self.tokenized = [
            self.tokenize(text) for text in self.texts
        ]

        self.bm25 = BM25Okapi(self.tokenized)

        self.embeddings = self.model.encode(
            self.texts,
            convert_to_numpy=True
        )

    def tokenize(self, text):
        return re.findall(r"\w+", text.lower())

    def search(self, question, top_k=5):

        query_tokens = self.tokenize(question)

        bm25_scores = self.bm25.get_scores(
            query_tokens
        )

        query_embedding = self.model.encode(
            [question],
            convert_to_numpy=True
        )

        vector_scores = cosine_similarity(
            query_embedding,
            self.embeddings
        )[0]

        def normalize(scores):
            maximum = max(scores)
            if maximum == 0:
                return scores
            return scores / maximum

        bm25_scores = normalize(bm25_scores)
        vector_scores = normalize(vector_scores)

        hybrid_scores = (
            0.5 * bm25_scores +
            0.5 * vector_scores
        )

        top15 = np.argsort(
            hybrid_scores
        )[::-1][:15]

        results = []

        for index in top15[:top_k]:
            results.append({
                "text": self.chunks[index]["text"],
                "page": self.chunks[index]["page"],
                "score": float(hybrid_scores[index])
            })

        return results
