# MLOps: FastAPI XGBoost Scorecard Serving

This repository demonstrates enterprise-grade model serving architecture for heavy Machine Learning models (like XGBoost/LightGBM) using Python and FastAPI.

## Architectural Highlights

### 1. Memory Lifecycle Management (Pre-warming)
Heavy ML models (often >1GB) should never be loaded per-request. This API utilizes FastAPI's `lifespan` context manager to load the model artifact into memory *before* the application starts accepting HTTP traffic. This ensures zero cold-start latency for the first request and prevents memory leaks during graceful shutdowns.

### 2. Strict Input Validation (The C++ Shield)
Since XGBoost relies on C++ binaries under the hood, passing unvalidated data types can cause segmentation faults and crash the entire worker. This project uses `Pydantic` to enforce strict schema validation (e.g., boundaries, data types) at the API gateway layer, intercepting garbage data before it hits the model engine.

### 3. Container-Ready
Includes a production-optimized `Dockerfile` for seamless deployment to Kubernetes or any container orchestration platform.

## Tech Stack
- Python 3.11+
- FastAPI & Uvicorn
- Pydantic (Data validation)
- MLOps / Model Serving Patterns