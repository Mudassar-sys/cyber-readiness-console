"""
FastAPI service exposing the readiness scoring engine.

Run:  uvicorn app:app --reload
Docs: http://localhost:8000/docs
"""
from typing import Dict, List

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

import scorer

app = FastAPI(title="Cyber Readiness API", version="1.0.0")

# allow the static frontend (Cloudflare Pages) to call this API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class AssessmentRequest(BaseModel):
    # {domain_key: ["yes" | "part" | "no", ...]}
    responses: Dict[str, List[str]]


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/domains")
def domains():
    return [{"key": d.key, "name": d.name, "questions": d.questions} for d in scorer.DOMAINS]


@app.post("/score")
def score(req: AssessmentRequest):
    return scorer.assess(req.responses)
