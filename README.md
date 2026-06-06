# Plagiarism Detector Using String Matching Algorithms

An industry-grade, multi-stage textual alignment verification system that uses cascading string matching algorithms to detect verbatim copying, structural text-shuffling, and paraphrasing across large document collections.

## 🚀 Key Architectural Features
- **Sub-Linear Search ($O(1)$ Lookup via MinHash LSH):** Avoids slow $O(N^2)$ comparisons by grouping similar text patterns into hyper-dimensional locality buckets.
- **Resilient Fingerprinting (Chazelle Winnowing):** Uses structural sampling of local hash minima to flag content edits, insertion changes, and word-shuffling.
- **Verbatim Validation Sequence Trackers:** Implements Knuth-Morris-Pratt (KMP) along with windowed Rabin-Karp rolling hashes to pinpoint matching text coordinates.
- **Linguistic Vector Alignments:** Integrates token-level Jaccard indexing models and TF-IDF cosine metrics to highlight subtle paraphrasing.
- **Full-Stack Interface UI Portal:** Exposes backend pipelines through automated FastAPI endpoints connected to a responsive React.js single-page dashboard.

## 📁 System Folder Blueprint
- `documents/`: Testing text corpora containing various types of sample plagiarism.
- `src/`: Core Python microservice backend algorithms and API routers.
- `src_frontend/`: User interface views, application state hooks, and client components.

## 🛠️ Step-by-Step Installation and Deployment Guide

### System Prerequisites
Ensure you have **Python 3.10+** and **Node.js (v18+)** installed on your machine.

### Backend Setup
```bash
# Create and activate Python virtual environment container
python -m venv venv
source venv/bin/activate  # On Windows use `.\venv\Scripts\activate`

# Install required modules
pip install -r requirements.txt

# Start the FastAPI web service backend
uvicorn src.app:app --host 127.0.0.1 --port 8000
![Application Dashboard](./assets/dashboard_home.png)