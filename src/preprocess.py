import re
import unicodedata
from typing import Tuple, List

def normalize_text(text: str) -> Tuple[str, List[int]]:
    """
    Normalizes input text while maintaining index positions to accurately highlight matches later.
    Strips punctuation and standardizes spacing.
    """
    cleaned_chars = []
    index_map = []
    
    for original_idx, char in enumerate(text):
        if char.isspace():
            normalized_char = " "
        else:
            normalized_char = unicodedata.normalize("NFKC", char)
            
        if re.match(r"[A-Za-z0-9 ]", normalized_char):
            cleaned_chars.append(normalized_char.lower())
            index_map.append(original_idx)
            
    raw_cleaned = "".join(cleaned_chars)
    
    # Compress multiple spaces into a single space
    final_chars = []
    final_map = []
    in_space = False
    
    for i, char in enumerate(raw_cleaned):
        if char == " ":
            if not in_space:
                final_chars.append(char)
                final_map.append(index_map[i])
                in_space = True
        else:
            final_chars.append(char)
            final_map.append(index_map[i])
            in_space = False
            
    return "".join(final_chars).strip(), final_map