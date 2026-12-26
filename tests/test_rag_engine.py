from src.rag_engine import LocalRAGEngine, chunk_text, tokenize


def test_tokenize_filters_stopwords():
    tokens = tokenize("The quick Audit report is stored locally in Python.")
    assert "the" not in tokens
    assert "is" not in tokens
    assert "audit" in tokens
    assert "python" in tokens


def test_chunk_text_overlap():
    text = " ".join(f"word{i}" for i in range(100))
    chunks = chunk_text(text, max_words=40, overlap=10)
    assert len(chunks) == 3
    assert chunks[0].split()[-10:] == chunks[1].split()[:10]


def test_search_and_risk_scan():
    engine = LocalRAGEngine()
    engine.index_document(
        "policy.md",
        "All records remain on local infrastructure. Never expose api_key=demo1234 or use http://insecure.example.com.",
    )
    engine.index_document(
        "notes.md",
        "Weekly backup verification completed cleanly with dual sign-off.",
    )
    results = engine.search("local infrastructure records", top_k=2)
    assert len(results) >= 1
    assert results[0].doc_id == "policy.md"

    findings = engine.scan_risks()
    rules = {f.rule for f in findings}
    assert "credential_exposure" in rules
    assert "unencrypted_transport" in rules


def test_offline_query_without_llm():
    engine = LocalRAGEngine()
    engine.index_document("guide.txt", "Offline retrieval verifies compliance documents locally.")
    resp = engine.query("How are documents verified?")
    assert resp["llm_used"] is False
    assert len(resp["sources"]) == 1
