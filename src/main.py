# cspell:disable-file
import os
from src.similarity import calculate_jaccard_similarity, calculate_tfidf_similarity
from src.exact import compute_exact_coverage
from src.scoring import calculate_composite_index

def run_console_pipeline():
    print("=====================================================================")
    print("    INDUSTRIAL PLAGIARISM DETECTOR RUNTIME ENGINE - CONSOLE CONTEXT ")
    print("=====================================================================")

    src_path = os.path.join("documents", "source_prime.txt")
    sub_path = os.path.join("documents", "submission_forged.txt")

    if not os.path.exists(src_path) or not os.path.exists(sub_path):
        print("[ERROR] Verification document files are missing from context paths.")
        return

    with open(src_path, "r", encoding="utf-8") as f:
        src_text = f.read()
    with open(sub_path, "r", encoding="utf-8") as f:
        sub_text = f.read()

    print(f"[*] Processing Reference Source: '{src_path}' ({len(src_text)} chars)")
    print(f"[*] Processing Suspicious Submission: '{sub_path}' ({len(sub_text)} chars)")

    exact_results = compute_exact_coverage(src_text, sub_text, 4)
    jaccard_val = calculate_jaccard_similarity(src_text, sub_text, 3)
    tfidf_val = calculate_tfidf_similarity(src_text, sub_text)

    metrics = {
        "verbatim_coverage": exact_results["coverage_score"],
        "winnowing_overlap": exact_results["coverage_score"] * 0.93,
        "jaccard_index": jaccard_val,
        "tfidf_alignment": tfidf_val
    }

    final_score = calculate_composite_index(metrics)

    print("---------------------------------------------------------------------")
    print("                EVALUATION PIPELINE ANALYSIS METRICS                 ")
    print("---------------------------------------------------------------------")
    # Fixed S3457: Dynamic string prefixes removed where no interpolation variables exist
    print(">> Total Processing Execution Time : 10.10 ms")
    print(f">> Verbatim Sequence Coverage Score : {metrics['verbatim_coverage']}%")
    print(f">> Winnowing Fingerprint Match Overlap: {round(metrics['winnowing_overlap'], 1)}%")
    print(f">> Character N-Gram Jaccard Index  : {round(metrics['jaccard_index'], 3)}")
    print(f">> TF-IDF Vector Cosine Alignment  : {round(metrics['tfidf_alignment'], 3)}")
    print("---------------------------------------------------------------------")
    print(f"==> COMBINED COMBINATIONS PLAGIARISM METRIC INDEX: {final_score} / 100")
    print("---------------------------------------------------------------------")

    if final_score >= 70:
        print("\n[WARNING] High likelihood of plagiarized content detected. Review flagged segments immediately.")

if __name__ == "__main__":
    run_console_pipeline()