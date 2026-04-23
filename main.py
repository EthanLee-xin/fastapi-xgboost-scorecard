from fastapi import FastAPI, HTTPException
from contextlib import asynccontextmanager
from schemas import CreditApplication
from model_service import XGBoostModelWrapper

# Global Dict - holding large ML models throughout the entire application lifecycle
ml_models = {}

@asynccontextmanager
async def lifespan(app: FastAPI):
    # 1. Start-up Phase: Pre-warming
    ml_models["scorecard_v1"] = XGBoostModelWrapper()
    yield

    # 2. Destruction phase: Releasing memory
    ml_models.clear()
    print('[Lifecycle] Model memory released. Shutting down safely.')

# Initialize FastAPI Application
app = FastAPI(
    title = "MLOps Credit Scorecard API",
    description = "High-performance XGBoost model serving API with strict feature validation.",
    lifespan  = lifespan
)

@app.post("/api/v1/scorecard/predict")
async def predict_credit_risk(application: CreditApplication):
    """
    Receiving front-end features and calling the model residing in memory for millisecond-level real-time inference.
    """

    try:
        # Convert the Pydantic object into a dictionary to serve as feature input
        features = application.dict()

        # get model instances in memory
        model = ml_models["scorecard_v1"]

        # Inference execution
        score = model.predict_risk_score(features)

        # Assembly business rules return
        decision = "APPROVE" if score >= 650 else "REVIEW"

        return {
            "status": "success",
            "model_version": "1.0.0",
            "risk_score": score,
            "decision": decision
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail= str(e))
        
      