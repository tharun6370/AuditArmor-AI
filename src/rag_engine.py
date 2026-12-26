"""Offline-first RAG retrieval, rule-based risk audit, and local LLM adapter.

Runs completely on local infrastructure with zero cloud API dependencies.
Uses pure-Python tokenization and TF-IDF cosine similarity for indexing and
retrieval, plus deterministic risk-signal scanning for audit checks.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass, field
import json
import math
import re
from typing import List, Optional
import urllib.error
import urllib.request

_STOPWORDS = {
    "a", "an", "and", "are", "as", "at", "be", "by", "for", "from", "in",
    "is", "it", "of", "on", "or", "that", "the", "this", "to", "with",
}

_RISK_PATTERNS = [
    ("credential_exposure", re.compile(r"(api[_-]?key|password|secret|private[_-]?key)\s*[:=]", re.I), "high"),
    ("unencrypted_transport", re.compile(r"\bhttp://(?!localhost|127\.0\.0\.1)", re.I), "medium"),
    ("missing_approval", re.compile(r"\b(pending approval|unapproved|missing sign[- ]?off|override)\b", re.I), "medium"),
    ("data_retention_gap", re.compile(r"\b(indefinite retention|no backup|unlogged access)\b", re.I), "high"),
]


def tokenize(text: str) -> List[str]:
    """Lowercase alphanumeric tokenizer with stopword filtering."""
    return [
        tok for tok in re.findall(r"[a-z0-9_]+", text.lower())
        if len(tok) > 1 and tok not in _STOPWORDS
    ]


def chunk_text(text: str, max_words: int = 120, overlap: int = 20) -> List[str]:
    """Split a document into overlapping word-bounded chunks."""
    words = text.split()
    if not words:
        return []
    if max_words <= overlap:
        raise ValueError("max_words must be greater than overlap")
    chunks: List[str] = []
    start = 0
    while start < len(words):
        end = min(start + max_words, len(words))
        chunks.append(" ".join(words[start:end]))
        if end == len(words):
            break
        start = end - overlap
    return chunks


@dataclass
class DocumentChunk:
    doc_id: str
    chunk_index: int
    text: str
    tokens: List[str] = field(default_factory=list)


@dataclass
class RetrievalResult:
    doc_id: str
    chunk_index: int
    score: float
    text: str


@dataclass
class RiskFinding:
    rule: str
    severity: str
    snippet: str
    doc_id: str


class LocalRAGEngine:
    """In-memory offline TF-IDF RAG engine with optional Ollama generation."""

    def __init__(self, max_words: int = 120, overlap: int = 20) -> None:
        self.max_words = max_words
        self.overlap = overlap
        self.chunks: List[DocumentChunk] = []

    def index_document(self, doc_id: str, content: str) -> int:
        """Chunk and index a document, returning the number of chunks added."""
        pieces = chunk_text(content, max_words=self.max_words, overlap=self.overlap)
        for idx, piece in enumerate(pieces):
            self.chunks.append(
                DocumentChunk(doc_id=doc_id, chunk_index=idx, text=piece, tokens=tokenize(piece))
            )
        return len(pieces)

    def _idf(self) -> dict[str, float]:
        n = len(self.chunks)
        if n == 0:
            return {}
        df: Counter[str] = Counter()
        for chunk in self.chunks:
            df.update(set(chunk.tokens))
        return {term: math.log((n + 1) / (count + 1)) + 1.0 for term, count in df.items()}

    def search(self, query: str, top_k: int = 3) -> List[RetrievalResult]:
        """Retrieve top-k most relevant chunks using TF-IDF cosine similarity."""
        if not self.chunks:
            return []
        q_tokens = tokenize(query)
        if not q_tokens:
            return []
        idf = self._idf()
        q_counts = Counter(q_tokens)
        q_vec = {t: (c / len(q_tokens)) * idf.get(t, 1.0) for t, c in q_counts.items()}
        q_norm = math.sqrt(sum(v * v for v in q_vec.values()))
        if q_norm == 0:
            return []

        scored: List[RetrievalResult] = []
        for chunk in self.chunks:
            if not chunk.tokens:
                continue
            c_counts = Counter(chunk.tokens)
            c_vec = {t: (c / len(chunk.tokens)) * idf.get(t, 1.0) for t, c in c_counts.items()}
            dot = sum(q_vec[t] * c_vec[t] for t in q_vec if t in c_vec)
            c_norm = math.sqrt(sum(v * v for v in c_vec.values()))
            if dot > 0 and c_norm > 0:
                scored.append(
                    RetrievalResult(
                        doc_id=chunk.doc_id,
                        chunk_index=chunk.chunk_index,
                        score=round(dot / (q_norm * c_norm), 4),
                        text=chunk.text,
                    )
                )
        scored.sort(key=lambda r: r.score, reverse=True)
        return scored[:top_k]

    def scan_risks(self) -> List[RiskFinding]:
        """Scan indexed chunks for deterministic compliance and security signals."""
        findings: List[RiskFinding] = []
        for chunk in self.chunks:
            for rule, pattern, severity in _RISK_PATTERNS:
                match = pattern.search(chunk.text)
                if match:
                    start = max(match.start() - 25, 0)
                    end = min(match.end() + 45, len(chunk.text))
                    findings.append(
                        RiskFinding(
                            rule=rule,
                            severity=severity,
                            snippet=chunk.text[start:end].strip(),
                            doc_id=chunk.doc_id,
                        )
                    )
        return findings

    def query(
        self,
        question: str,
        top_k: int = 3,
        ollama_url: Optional[str] = None,
        model: str = "llama3.2",
    ) -> dict:
        """Answer a question using retrieved context and optional local Ollama."""
        results = self.search(question, top_k=top_k)
        context = "\n---\n".join(f"[{r.doc_id}#{r.chunk_index}] {r.text}" for r in results)
        answer = (
            "Offline retrieval completed. Top supporting passages attached."
            if results
            else "No matching passages found in the local index."
        )
        llm_used = False
        if ollama_url and results:
            prompt = (
                "Answer concisely using only the provided local context.\n\n"
                f"Context:\n{context}\n\nQuestion: {question}"
            )
            payload = json.dumps({"model": model, "prompt": prompt, "stream": False}).encode("utf-8")
            req = urllib.request.Request(
                f"{ollama_url.rstrip('/')}/api/generate",
                data=payload,
                headers={"Content-Type": "application/json"},
                method="POST",
            )
            try:
                with urllib.request.urlopen(req, timeout=20) as resp:
                    body = json.loads(resp.read().decode("utf-8"))
                    if body.get("response"):
                        answer = body["response"].strip()
                        llm_used = True
            except (urllib.error.URLError, TimeoutError, ValueError):
                pass
        return {
            "question": question,
            "answer": answer,
            "llm_used": llm_used,
            "sources": [r.__dict__ for r in results],
        }
