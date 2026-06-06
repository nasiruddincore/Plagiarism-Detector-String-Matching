# cspell:disable-file
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def calculate_jaccard_similarity(text_a: str, text_b: str, n: int = 3) -> float:
    """Calculates character-level N-gram Jaccard Similarity Index."""
    def get_ngrams(text: str, ngram_size: int):
        return {text[i:i+ngram_size] for i in range(len(text) - ngram_size + 1)}

    ngrams_a = get_ngrams(text_a, n)
    ngrams_b = get_ngrams(text_b, n)
    
    if not ngrams_a and not ngrams_b:
        return 1.0
        
    intersection = ngrams_a.intersection(ngrams_b)
    union = ngrams_a.union(ngrams_b)
    return len(intersection) / len(union)

def calculate_tfidf_similarity(text_a: str, text_b: str) -> float:
    """Calculates alignment using a TF-IDF Vector Alignment configuration."""
    vectorizer = TfidfVectorizer()
    try:
        tfidf_matrix = vectorizer.fit_transform([text_a, text_b])
        return float(cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0])
    except ValueError:
        return 0.0