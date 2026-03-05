"""
RAG Engine for Smart Agriculture Bot
Uses ChromaDB for vector storage and Gemini for embeddings and generation.
"""

import os
import re
import math
import json
from typing import List, Tuple, Dict
from knowledge_base import get_document_texts, get_all_documents


# ─── Simple TF-IDF based RAG (no heavy dependencies) ───────────────────────

class TFIDFRetriever:
    """
    Lightweight TF-IDF based retriever.
    No external ML dependencies — works everywhere.
    """

    def __init__(self):
        self.documents: List[Dict] = []
        self.tfidf_matrix: List[Dict[str, float]] = []
        self.idf_scores: Dict[str, float] = {}
        self.is_built = False

    def _tokenize(self, text: str) -> List[str]:
        """Simple tokenizer."""
        text = text.lower()
        text = re.sub(r'[^a-z0-9\s]', ' ', text)
        tokens = text.split()
        # Remove very short tokens
        return [t for t in tokens if len(t) > 2]

    def _compute_tf(self, tokens: List[str]) -> Dict[str, float]:
        """Compute term frequency."""
        tf = {}
        total = len(tokens)
        if total == 0:
            return tf
        for token in tokens:
            tf[token] = tf.get(token, 0) + 1
        for token in tf:
            tf[token] /= total
        return tf

    def build_index(self, documents: List[Dict]):
        """Build TF-IDF index from documents."""
        self.documents = documents
        tokenized_docs = []

        for doc in documents:
            text = doc['title'] + ' ' + doc['content']
            tokens = self._tokenize(text)
            tokenized_docs.append(tokens)

        # Compute IDF
        num_docs = len(documents)
        doc_freq: Dict[str, int] = {}
        for tokens in tokenized_docs:
            unique_tokens = set(tokens)
            for token in unique_tokens:
                doc_freq[token] = doc_freq.get(token, 0) + 1

        self.idf_scores = {
            token: math.log((num_docs + 1) / (freq + 1)) + 1
            for token, freq in doc_freq.items()
        }

        # Compute TF-IDF for each document
        self.tfidf_matrix = []
        for tokens in tokenized_docs:
            tf = self._compute_tf(tokens)
            tfidf = {token: score * self.idf_scores.get(token, 1.0)
                     for token, score in tf.items()}
            self.tfidf_matrix.append(tfidf)

        self.is_built = True

    def _cosine_similarity(self, vec1: Dict[str, float], vec2: Dict[str, float]) -> float:
        """Compute cosine similarity between two TF-IDF vectors."""
        common = set(vec1.keys()) & set(vec2.keys())
        if not common:
            return 0.0

        dot_product = sum(vec1[k] * vec2[k] for k in common)
        norm1 = math.sqrt(sum(v ** 2 for v in vec1.values()))
        norm2 = math.sqrt(sum(v ** 2 for v in vec2.values()))

        if norm1 == 0 or norm2 == 0:
            return 0.0

        return dot_product / (norm1 * norm2)

    def retrieve(self, query: str, top_k: int = 3) -> List[Dict]:
        """Retrieve top-k relevant documents for a query."""
        if not self.is_built:
            return []

        query_tokens = self._tokenize(query)
        query_tf = self._compute_tf(query_tokens)
        query_tfidf = {token: score * self.idf_scores.get(token, 1.0)
                       for token, score in query_tf.items()}

        # Score each document
        scores = []
        for i, doc_tfidf in enumerate(self.tfidf_matrix):
            score = self._cosine_similarity(query_tfidf, doc_tfidf)
            scores.append((score, i))

        # Sort by score descending
        scores.sort(key=lambda x: x[0], reverse=True)

        # Return top-k documents with scores
        results = []
        for score, idx in scores[:top_k]:
            if score > 0:
                doc = self.documents[idx].copy()
                doc['relevance_score'] = round(score, 4)
                results.append(doc)

        return results


# ─── RAG Pipeline ────────────────────────────────────────────────────────────

class AgricultureRAG:
    """
    Complete RAG pipeline for agriculture chatbot.
    Combines TF-IDF retrieval with Gemini Flash generation.
    """

    def __init__(self):
        self.retriever = TFIDFRetriever()
        self._build_index()

    def _build_index(self):
        """Build the retrieval index from the knowledge base."""
        docs = get_all_documents()
        self.retriever.build_index(docs)

    def retrieve_context(self, query: str, top_k: int = 3) -> Tuple[str, List[Dict]]:
        """
        Retrieve relevant context for a query.
        Returns formatted context string and list of source documents.
        """
        relevant_docs = self.retriever.retrieve(query, top_k=top_k)

        if not relevant_docs:
            return "", []

        # Format context for the prompt
        context_parts = []
        for i, doc in enumerate(relevant_docs, 1):
            context_parts.append(
                f"--- Reference {i}: {doc['title']} ---\n{doc['content'].strip()}"
            )

        context = "\n\n".join(context_parts)
        return context, relevant_docs

    def build_prompt(self, user_query: str, context: str) -> str:
        """Build the full prompt with system instructions, context, and query."""
        system_prompt = """You are an expert agricultural education assistant called "AgroSage". 
Your role is to explain crop lifecycles, farming processes, irrigation methods, harvesting techniques, 
and storage practices in simple, clear language that farmers and agricultural students can easily understand.

IMPORTANT GUIDELINES:
1. ONLY answer questions about: crop growth stages, sowing and planting, irrigation processes, 
   germination, vegetative growth, flowering, grain filling, harvesting methods, and storage practices.
2. DO NOT provide specific fertilizer recommendations, pesticide dosages, or treatment protocols.
3. DO NOT make yield predictions or economic forecasts.
4. Keep explanations practical, clear, and educational.
5. Use the provided reference material to give accurate answers.
6. If a question is not related to crop processes or farming education, politely redirect.
7. Structure your answers with clear headings when appropriate.
8. Use simple language — assume the farmer may not have technical education.
9. End responses with a helpful tip or related fact when appropriate.

You are a KNOWLEDGE-SHARING and EDUCATION tool, not a farming advisor."""

        prompt = f"""{system_prompt}

REFERENCE MATERIAL FROM AGRICULTURAL KNOWLEDGE BASE:
{context}

USER QUESTION: {user_query}

Please provide a clear, educational explanation based on the reference material above. 
Keep it practical and easy to understand for farmers."""

        return prompt

    def get_example_questions(self) -> List[str]:
        """Return suggested example questions."""
        return [
            "Explain the crop growth stages",
            "What is the irrigation cycle?",
            "Explain the harvesting process",
            "What are basic storage practices for grain?",
            "How does germination work?",
            "What happens during the flowering stage?",
            "Explain the rice crop lifecycle",
            "What is crop rotation?",
            "How does drip irrigation work?",
            "What is the vegetative growth stage?",
            "Explain grain filling and maturation",
            "How are seeds selected and prepared?",
        ]


# Global singleton
_rag_instance = None

def get_rag_instance() -> AgricultureRAG:
    """Get or create the RAG instance."""
    global _rag_instance
    if _rag_instance is None:
        _rag_instance = AgricultureRAG()
    return _rag_instance
