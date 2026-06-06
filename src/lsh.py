# cspell:disable-file
import random
import numpy as np
from typing import Set, List, Dict

try:
    import mmh3
except ModuleNotFoundError:
    import pymmh3 as mmh3

class MinHashEngine:
    def __init__(self, num_permutations: int = 100, seed: int = 42):
        self.num_permutations = num_permutations
        random.seed(seed)
        self.hash_seeds = [random.randint(1, (1 << 31) - 1) for _ in range(num_permutations)]
        
    def generate_signature(self, tokens: Set[str]) -> np.ndarray:
        signature = np.full(self.num_permutations, (1 << 31) - 1, dtype=np.uint32)
        if not tokens:
            return signature
            
        for token in tokens:
            for i in range(self.num_permutations):
                hash_val = mmh3.hash(token, self.hash_seeds[i], signed=False)
                if hash_val < signature[i]:
                    signature[i] = hash_val
        return signature

class LocalitySensitiveHashing:
    def __init__(self, bands: int = 20, rows: int = 5):
        self.bands = bands
        self.rows = rows
        self.hash_tables: List[Dict[bytes, List[str]]] = [{} for _ in range(bands)]
        
    def insert_document(self, doc_id: str, signature: np.ndarray):
        for band_idx in range(self.bands):
            start_row = band_idx * self.rows
            end_row = start_row + self.rows
            band_bytes = signature[start_row:end_row].tobytes()
            
            self.hash_tables[band_idx].setdefault(band_bytes, []).append(doc_id)
            
    def query_candidates(self, signature: np.ndarray) -> List[str]:
        candidates = set()
        for band_idx in range(self.bands):
            start_row = band_idx * self.rows
            end_row = start_row + self.rows
            band_bytes = signature[start_row:end_row].tobytes()
            
            matching_docs = self.hash_tables[band_idx].get(band_bytes, [])
            candidates.update(matching_docs)
        return list(candidates)