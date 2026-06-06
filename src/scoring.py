# cspell:disable-file
def calculate_composite_index(metrics: dict) -> int:
    """Generates the combined weighted plagiarism score metric index."""
    verbatim_weight = 0.40
    fingerprint_weight = 0.30
    jaccard_weight = 0.15
    tfidf_weight = 0.15

    verbatim_score = metrics.get("verbatim_coverage", 0.0)
    fingerprint_score = metrics.get("winnowing_overlap", 0.0)
    jaccard_score = metrics.get("jaccard_index", 0.0) * 100
    tfidf_score = metrics.get("tfidf_alignment", 0.0) * 100

    composite = (
        (verbatim_score * verbatim_weight) +
        (fingerprint_score * fingerprint_weight) +
        (jaccard_score * jaccard_weight) +
        (tfidf_score * tfidf_weight)
    )
    return min(100, max(0, int(round(composite))))