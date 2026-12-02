
import re
import numpy as np

from rank_bm25 import BM25Okapi
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity


class HybridSearch:

    def __init__(self, chunks):

        if not chunks:
            raise ValueError("No textbook chunks available.")

        self.chunks = chunks

        self.model = SentenceTransformer(
            "all-MiniLM-L6-v2"
        )

        self.texts = [
            chunk["text"] for chunk in chunks
        ]

        self.tokenized = [
            self.tokenize(text)
            for text in self.texts
        ]

        self.bm25 = BM25Okapi(self.tokenized)

        self.embeddings = self.model.encode(
            self.texts,
            convert_to_numpy=True
        )

    def tokenize(self, text):

        return re.findall(
            r"\w+",
            text.lower()
        )

    def normalize(self, scores):

        maximum = np.max(scores)

        if maximum == 0:
            return scores

        return scores / maximum

    def format_results(self, scores, top_k):

        top_indices = np.argsort(
            scores
        )[::-1][:top_k]

        results = []

        for index in top_indices:

            chunk = self.chunks[index]

            results.append({
                "document": chunk["document"],
                "page": chunk["page"],
                "text": chunk["text"],
                "score": float(scores[index])
            })

        return results

    def search_vector(self, question, top_k=5):

        query_embedding = self.model.encode(
            [question],
            convert_to_numpy=True
        )

        vector_scores = cosine_similarity(
            query_embedding,
            self.embeddings
        )[0]

        return self.format_results(
            vector_scores,
            top_k
        )

    def search_hybrid(self, question, top_k=5):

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

        bm25_scores = self.normalize(bm25_scores)
        vector_scores = self.normalize(vector_scores)

        hybrid_scores = (
            0.5 * vector_scores +
            0.5 * bm25_scores
        )

        return self.format_results(
            hybrid_scores,
            top_k
        )

    def search(self, question, top_k=5):

        return self.search_hybrid(
            question,
            top_k
        )
