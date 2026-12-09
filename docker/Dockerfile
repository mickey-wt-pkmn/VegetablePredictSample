# Python 開発環境用 Dockerfile
FROM python:3.12.16-slim

RUN apt-get update \
 && apt-get upgrade -y \
 && rm -rf /var/lib/apt/lists/*

# pip・setuptools を最新化
RUN pip install --no-cache-dir --upgrade pip setuptools

# 作業ディレクトリを設定
WORKDIR /app

# 依存関係をコピーしてインストール
COPY ./api/requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

EXPOSE 8000
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--reload"]