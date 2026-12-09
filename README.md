# VegetablePredictSample
1週間の料理回数(サラダ・炒め物・スープ)の CSV データから、よく消費する野菜(トマト・キャベツ・玉ねぎ)を機械学習(`RandomForestClassifier`)で学習・推論する FastAPI + Docker の検証用サンプルです。  

## 構成
- `api/train.py`：`train.csv` を読み込み、`RandomForestClassifier` で学習したモデルを `model.joblib` に保存します
- `api/routers/predict_router.py`：ヘルスチェック(`GET /api/predict/ping`)と推論(`POST /api/predict/invocations`)を提供します
- `api/services/predict_service.py`：保存済みモデルを読み込み、予測結果(`prediction`)と各野菜への得票割合(`probabilities`)を返します
- `api/schemas/query_schema.py`：Pydantic によるリクエスト / レスポンスの型定義・バリデーションを行っています

## 起動・動作確認手順
1. 環境変数ファイルの作成
```bash
cp api/.env.example api/.env
```
2. ビルド・コンテナ起動・モデル学習
```bash
make init
```
3. ヘルスチェック・推論テスト
```bash
make ping
make predict
```
4. 推論結果の例(`make predict`)
```json
{
    "results": [
        {
            "prediction": "トマト",
            "probabilities": {
                "キャベツ": 0.0,
                "トマト": 1.0,
                "玉ねぎ": 0.0
            }
        },
        {
            "prediction": "キャベツ",
            "probabilities": {
                "キャベツ": 0.98,
                "トマト": 0.0,
                "玉ねぎ": 0.02
            }
        },
        {
            "prediction": "玉ねぎ",
            "probabilities": {
                "キャベツ": 0.0,
                "トマト": 0.02,
                "玉ねぎ": 0.98
            }
        },
        {
            "prediction": "キャベツ",
            "probabilities": {
                "キャベツ": 0.54,
                "トマト": 0.46,
                "玉ねぎ": 0.0
            }
        },
        {
            "prediction": "トマト",
            "probabilities": {
                "キャベツ": 0.32,
                "トマト": 0.34,
                "玉ねぎ": 0.34
            }
        }
    ]
}
```

## 動作環境
- Docker / Docker Compose
- Python 3.12(`python:3.12.16-slim`)
- FastAPI / scikit-learn / pandas / joblib