# Plagiarism Detection Engine

An industrial-grade, full-stack text similarity analytics pipeline designed to detect content duplication, structural derivation, and academic anomalies. Built with a highly responsive React frontend and a robust Python FastAPI backend microservice, this architecture executes deterministic string matching alongside statistical and vector similarity models to provide holistic content evaluation.

---

## 🚀 Key Features

* **Verbatim String Tracking:** Linear-time exact string lookup utilizing advanced indexing patterns.
* **Multi-Model Analytics:** Combines character overlap metrics with token-based and structural similarity scores.
* **State-Driven Alerts:** Clean, security-focused UI alert component replacing unsafe browser `alert()` models.
* **Responsive Metrics Dashboard:** Real-time rendering of alignment indexes, coverage scores, and flagged source segments.

---

## 🛠️ Tech Stack

* **Frontend:** React (Vite Dev Engine), JavaScript (ES6+), Vanilla Inline CSS Components
* **Backend:** Python 3.10+, FastAPI Framework, Pydantic v2 (Data Validation), Uvicorn (ASGI Web Server)

---

## 📁 Project Architecture

```text
Plagiarism-Detector-String-Matching/
│
├── src/                       # FastAPI Backend Microservice
│   ├── app.py                 # Core API Routing & Endpoint Logic
│   ├── exact.py               # Verbatim Match Tracking Engine
│   ├── similarity.py          # Jaccard & Vector Token Computations
│   └── scoring.py             # Composite Weight Synthesizer
│
├── src_frontend/              # React Frontend Application
│   ├── App.jsx                # UI Container, Event Handlers & Layout
│   └── main.jsx               # React Virtual DOM Anchor Root Entry
│
├── index.html                 # Root Template Injection Layout
├── vite.config.js             # Vite Dev System Reverse-Proxy Config
├── requirements.txt           # Python Pipeline Dependency Matrix
└── package.json               # Node Module Script Target Allocations
