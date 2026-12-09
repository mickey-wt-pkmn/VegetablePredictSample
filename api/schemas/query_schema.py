from pydantic import BaseModel, Field

class WeeklyFoodFeature(BaseModel):
    salad_count: int = Field(..., ge=0, description="週にサラダを作った回数")
    stir_fry_count: int = Field(..., ge=0, description="週の炒め物回数")
    soup_count: int = Field(..., ge=0, description="週のスープ回数")

class PredictRequest(BaseModel):
    items: list[WeeklyFoodFeature] = Field(..., min_length=1, description="予測したい週の食生活データ一覧")

class PredictionResult(BaseModel):
    prediction: str = Field(..., description="最も得票数が多かった野菜")
    probabilities: dict[str, float] = Field(..., description="各野菜への投票割合(0.0〜1.0)")

class PredictResponse(BaseModel):
    results: list[PredictionResult] = Field(..., description="予測結果一覧")