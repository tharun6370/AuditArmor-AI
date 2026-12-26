"""Command-line entry point for the offline-first AuditArmor-AI RAG engine."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import List

from .rag_engine import LocalRAGEngine


def load_files(paths: List[Path], engine: LocalRAGEngine) -> int:
    total = 0
    for path in paths:
        if path.is_file():
            content = path.read_text(encoding="utf-8", errors="ignore")
            total += engine.index_document(path.name, content)
    return total


def main() -> None:
    parser = argparse.ArgumentParser(description="AuditArmor-AI local RAG & risk audit CLI")
    parser.add_argument("files", nargs="+", type=Path, help="Local text/markdown files to index")
    parser.add_argument("--query", "-q", type=str, help="Question to answer from indexed files")
    parser.add_argument("--top-k", type=int, default=3, help="Number of passages to retrieve")
    parser.add_argument("--scan", action="store_true", help="Run deterministic risk-signal scan")
    parser.add_argument("--ollama-url", type=str, default=None, help="Optional local Ollama URL (e.g. http://localhost:11434)")
    parser.add_argument("--model", type=str, default="llama3.2", help="Local Ollama model name")
    args = parser.parse_args()

    engine = LocalRAGEngine()
    chunks_indexed = load_files(args.files, engine)
    output: dict = {"chunks_indexed": chunks_indexed}

    if args.scan:
        output["risk_findings"] = [f.__dict__ for f in engine.scan_risks()]
    if args.query:
        output["rag_result"] = engine.query(
            args.query, top_k=args.top_k, ollama_url=args.ollama_url, model=args.model
        )
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
