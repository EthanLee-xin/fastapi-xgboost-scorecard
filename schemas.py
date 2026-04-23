from pydantic import BaseModel, Field

class CreditApplication(BaseModel):
    """
    Feature Validation
    Prevent dirty data from damaging the underlying layer
    """
    age: int = Field(..., ge=18, le=100, description="Applicant age")
    annual_income: float = Field(..., ge=0, description="Annual income in USD")
    debt_to_income_ratio: float = Field(..., ge=0.0, le=1.0, description="DTI ratio (0-1)")
    credit_history_months: int = Field(..., ge=0, description="Length of credit history")

    class Config:
        json_schema_extra = {
            "example": {
                "age": 30,
                "annual_income": 85000.0,
                "debt_to_income_ratio": 0.35,
                "creadi_history_months": 48
            }
        }