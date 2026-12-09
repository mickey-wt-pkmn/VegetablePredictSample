from fastapi import APIRouter, Depends, HTTPException
from functools import lru_cache
from schemas.query_schema import PredictRequest, PredictResponse
from services.predict_service import PredictService

router = APIRouter(prefix="/predict", tags=["predict"])

# Service(シングルトン)
@lru_cache
def _get_predict_service() -> PredictService:
	return PredictService()


# API
@router.get("/ping")
def ping(service: PredictService = Depends(_get_predict_service)):
    return {
        "status": "ok",
        "model_loaded": service.exist()
    }

@router.post("/invocations", response_model=PredictResponse)
def invocations(
    request: PredictRequest, 
    service: PredictService = Depends(_get_predict_service)) -> PredictResponse:

    if not service.exist():
        raise HTTPException(status_code=503, detail="model file not found.")
    preds = service.predict(request.items)
    return PredictResponse(results=preds)