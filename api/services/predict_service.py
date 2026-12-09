from pathlib import Path
import joblib
from config import settings
from schemas.query_schema import WeeklyFoodFeature, PredictionResult

class PredictService:
    _model_path: Path

    def __init__(self):
        self._model_path =  Path(settings.model_path)

    # モデルの存在チェック
    def exist(self) -> bool:
        return self._model_path.exists()

    # 予測
    def predict(self, items: list[WeeklyFoodFeature]) -> list[PredictionResult]:
        model = joblib.load(self._model_path)
        features = [
            [item.salad_count, item.stir_fry_count, item.soup_count]
            for item in items
        ]
        preds = model.predict(features).tolist()
        probas = model.predict_proba(features).tolist()
        classes = [str(c) for c in model.classes_]

        results: list[PredictionResult] = []

        for pred, proba in zip(preds, probas):
            prob_dict = {
                veg: round(float(score), 2)
                for veg, score in zip(classes, proba)
            }
            results.append(
                PredictionResult(
                    prediction=str(pred),
                    probabilities=prob_dict
                )
            )
        return results
    