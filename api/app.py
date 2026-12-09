from fastapi import FastAPI, APIRouter
from routers.predict_router import router as predict_router

app = FastAPI()

# Router 読み込み(APIRouter(親) に prefix="/api" をつけることで全ての router に適用)
api_router = APIRouter(prefix="/api")
api_router.include_router(predict_router)

app.include_router(api_router)