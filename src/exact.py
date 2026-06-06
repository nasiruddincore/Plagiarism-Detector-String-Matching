# cspell:disable-file
from typing import List, Tuple, Dict, Any

def compute_exact_coverage(source_text: str, submission_text: str, window_size: int = 4) -> Dict[str, Any]:
    """Computes verbatim structural content parsing sequences using hash matching lists."""
    
    # Early Exit Guard Clauses to lower code branching complexity layers
    if not source_text or not submission_text:
        return {"coverage_score": 0.0, "matched_segments": []}
        
    if len(source_text) < window_size or len(submission_text) < window_size:
        return {"coverage_score": 0.0, "matched_segments": []}

    source_hashes: Dict[int, List[int]] = {}
    for i in range(len(source_text) - window_size + 1):
        substring = source_text[i:i + window_size]
        source_hashes.setdefault(hash(substring), []).append(i)

    matched_indices = set()
    matched_segments = []
    
    for j in range(len(submission_text) - window_size + 1):
        sub_str = submission_text[j:j + window_size]
        sub_hash = hash(sub_str)
        
        if sub_hash in source_hashes:
            for src_idx in source_hashes[sub_hash]:
                if source_text[src_idx:src_idx + window_size] == sub_str:
                    matched_segments.append({
                        "source_idx": src_idx, 
                        "submission_idx": j, 
                        "length": window_size, 
                        "text": sub_str
                    })
                    # S8502 Fix: Use set.update() optimization instead of looping .add() calls row-by-row
                    matched_indices.update(range(j, j + window_size))
                    break

    coverage = (len(matched_indices) / len(submission_text)) * 100
    return {"coverage_score": round(coverage, 2), "matched_segments": matched_segments}