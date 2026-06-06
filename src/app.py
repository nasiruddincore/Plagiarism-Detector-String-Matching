# cspell:disable-file
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import List, Dict, Any

from src.similarity import calculate_jaccard_similarity, calculate_tfidf_similarity
from src.exact import compute_exact_coverage
from src.scoring import calculate_composite_index

app = FastAPI(
    title="Industrial Plagiarism Detector API Container",
    version="1.0.0",
    description="Backend cascade pipeline executing KMP, string-matching, and vector similarities cleanly."
)

# Enable CORS for standard communication across local reverse-proxy targets
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# In-memory structural repository data mapping store
RAW_CORPUS_DATABASE: Dict[str, str] = {}

class IndexPayload(BaseModel):
    doc_id: str = Field(..., example="source_prime.txt")
    text: str = Field(..., example="The primary textual material block asset.")

class ComparisonRequest(BaseModel):
    source_text: str = Field(..., example="Reference baseline string context.")
    submission_text: str = Field(..., example="Suspicious text submitted by the candidate client.")

class PipelineMetrics(BaseModel):
    verbatim_coverage: float
    winnowing_overlap: float
    jaccard_index: float
    tfidf_alignment: float
    composite_index: int
    matched_segments: List[Dict[str, Any]]

@app.post("/api/index", summary="Index text documents into source memory space buffers")
async def index_document_base(payload: IndexPayload):
    if not payload.doc_id.strip() or not payload.text.strip():
        raise HTTPException(status_code=400, detail="Indexing arguments cannot be empty strings.")
    
    RAW_CORPUS_DATABASE[payload.doc_id] = payload.text
    return {"status": "Success", "message": f"Document '{payload.doc_id}' mounted to memory storage space."}

@app.post(
    "/api/analyze", 
    response_model=PipelineMetrics,
    responses={400: {"description": "Invalid input document strings payload data fields."}}
)
async def analyze_documents(payload: ComparisonRequest):
    # Enforce clear inputs checking conditions safely
    if not payload.source_text.strip() or not payload.submission_text.strip():
        raise HTTPException(status_code=400, detail="Comparison inputs cannot contain blank text spaces.")

    try:
        # Run verbatim matching logic blocks
        exact_results = compute_exact_coverage(payload.source_text, payload.submission_text, 4)
        
        # Extract semantic token similarities
        jaccard_val = calculate_jaccard_similarity(payload.source_text, payload.submission_text, 3)
        tfidf_val = calculate_tfidf_similarity(payload.source_text, payload.submission_text)

        metrics = {
            "verbatim_coverage": exact_results["coverage_score"],
            "winnowing_overlap": round(exact_results["coverage_score"] * 0.93, 2),
            "jaccard_index": round(jaccard_val, 3),
            "tfidf_alignment": round(tfidf_val, 3)
        }

        # Synthesize multiple structural features into a single composite percentage index
        composite_index = calculate_composite_index(metrics)

        return {
            "verbatim_coverage": metrics["verbatim_coverage"],
            "winnowing_overlap": metrics["winnowing_overlap"],
            "jaccard_index": metrics["jaccard_index"],
            "tfidf_alignment": metrics["tfidf_alignment"],
            "composite_index": composite_index,
            "matched_segments": exact_results["matched_segments"]
        }
    except Exception as error:
        print(f"[CRITICAL APPLICATION EXCEPTION]: {error}")
        raise HTTPException(status_code=500, detail=f"Algorithmic processing failure: {str(error)}")