import hashlib
from typing import List, Tuple, Generator

def generate_word_shingles(text: str, k: int = 5) -> Generator[Tuple[int, str], None, None]:
    """Generates word-level token shingles (k-grams) from text."""
    tokens = text.split()
    for i in range(len(tokens) - k + 1):
        yield i, " ".join(tokens[i:i + k])

def hash_shingle_to_int(shingle: str) -> int:
    """Hashes a text shingle into a structured 64-bit integer."""
    return int(hashlib.blake2b(shingle.encode("utf-8"), digest_size=8).hexdigest(), 16)

def compute_winnow_fingerprints(text: str, k: int = 5, t: int = 9) -> List[Tuple[int, int]]:
    """
    Implements the Winnowing Algorithm to select local minimum hash values as document fingerprints.
    """
    window_size = max(1, t - k + 1)
    shingle_stream = list(generate_word_shingles(text, k))
    
    if not shingle_stream:
        return []
        
    hashed_stream = [(pos, hash_shingle_to_int(shingle)) for pos, shingle in shingle_stream]
    fingerprints = []
    previous_minimum = (-1, -1)
    
    for i in range(len(hashed_stream) - window_size + 1):
        current_window = hashed_stream[i:i + window_size]
        # Choose rightmost minimal value to maintain consistency across boundary shifts
        current_minimum = current_window[0]
        for item in current_window:
            if item[1] <= current_minimum[1]:
                current_minimum = item
                
        if current_minimum[0] != previous_minimum[0]:
            fingerprints.append(current_minimum)
            previous_minimum = current_minimum
            
    return fingerprints