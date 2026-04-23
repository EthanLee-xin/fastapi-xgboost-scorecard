import time

class XGBoostModelWrapper:
    """
    Model Serving
    Avoid repeatedly loading large model files on each request
    """

    def __init__(self):
        self.model_loaded = False
        self._load_model_from_disk()
    
    def _load_model_from_disk(self):
        print('[MLOps] Bootstrapping XGBoost Scorecard Model...')
        # Time taken to read a .bin model file into memory
        time.sleep(1.5)
        self.model_loaded = True
        print('[MLOps] Model loaded into memory successfully. Ready for inference')

    def predict_risk_score(self, features: dict) -> int:
        if not self.model_loaded:
            raise RuntimeError('Model is not loaded!')
        
        # Feature-based tree model scoring logic 
        # (Simple pseudo-logic is used to replace the XGBoost calls)
        base_score = 600
        if features['annual_income'] > 50000:
            base_score += 50
        if features['debt_to_income_ratio'] > 0.5:
            base_score -= 100
        
        return max(300, min(850, base_score)) # creadit score normally on 300-850