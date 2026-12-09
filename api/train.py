from pathlib import Path
import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from config import settings

INPUT_CSV = Path(settings.input_csv)
MODEL_PATH = Path(settings.model_path)

# 特徴量
FEATURE_COLUMNS = [
    "salad_count",
    "stir_fry_count",
    "soup_count",
]
# 正解ラベル
TARGET_COLUMN = "target_vegetable"


def main():
    df = pd.read_csv(INPUT_CSV)
    X = df[FEATURE_COLUMNS]
    Y = df[TARGET_COLUMN]

    # 決定木を作って多数決(n_estimators = 50本(50~100 で精度が天井になる(default: 100)), random_state=乱数のシード値)
    # 「サラダが4回以上ならトマト」「スープが4回以上なら玉ねぎ」のような 条件分岐のツリー(決定木) をたくさん作って、最後に多数決で答えを決める
    model = RandomForestClassifier(n_estimators=50, random_state=42)
    # 学習を実行
    model.fit(X, Y)

    MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, MODEL_PATH)
    print(f"model saved to {MODEL_PATH}")

if __name__ == "__main__":
    main()