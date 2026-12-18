#!/usr/bin/env python3
"""API HTTP optionnelle (FastAPI) autour de l'agent documentaire.

Le moteur (package `agent`) ne dépend que de la bibliothèque standard.
Cette couche web est optionnelle : elle s'active après
`pip install -r requirements.txt`.

Lancement :
    uvicorn api:app --reload
    curl "http://127.0.0.1:8000/ask?q=Qu'est-ce que Syntropie ?"
"""

from __future__ import annotations

import os

try:
    from fastapi import FastAPI, Query
except ImportError as exc:  # pragma: no cover - message d'aide explicite
    raise SystemExit(
        "FastAPI n'est pas installé. Le CLI fonctionne sans lui : "
        "python cli.py --help. Pour l'API : pip install -r requirements.txt"
    ) from exc

from agent import DocumentAgent, DocumentIndex

DOCS = os.environ.get("AGENT_DOCS", "data/exemples")

index = DocumentIndex.from_folder(DOCS)
agent = DocumentAgent(index)

app = FastAPI(
    title="Agent IA documentaire — Syntropie",
    description="Réponses sourcées sur un corpus documentaire local.",
    version="0.1.0",
)


@app.get("/health")
def health() -> dict:
    return {"status": "ok", "passages": len(index), "docs": DOCS}


@app.get("/ask")
def ask(q: str = Query(..., description="Question en langage naturel")) -> dict:
    return agent.answer(q)


@app.get("/search")
def search(q: str = Query(...), top_k: int = 3) -> dict:
    results = agent.retrieve(q) if top_k == 3 else DocumentAgent(index, top_k).retrieve(q)
    return {
        "query": q,
        "results": [
            {"source": p.source, "passage": p.index, "score": round(s, 3),
             "text": p.text}
            for p, s in results
        ],
    }
