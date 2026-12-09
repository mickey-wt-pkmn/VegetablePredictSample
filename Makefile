# 初期化
init:
	docker compose up -d --build --remove-orphans
	@make data
# 破棄
destroy:
	docker compose down --rmi all --volumes --remove-orphans
# 再生成	
remake:
	@make destroy
	@make init
# 学習
data:
	docker compose exec api python train.py

# ヘルスチェック
ping:
	curl -s http://localhost:8000/api/predict/ping

# 予測テスト(はっきり分かれる3件 + 票が割れるせめぎ合い2件)
predict:
	curl -s -X POST http://localhost:8000/api/predict/invocations \
		-H "Content-Type: application/json" \
		-d '{ \
			"items": [ \
				{"salad_count": 6, "stir_fry_count": 1, "soup_count": 1}, \
				{"salad_count": 1, "stir_fry_count": 5, "soup_count": 1}, \
				{"salad_count": 1, "stir_fry_count": 1, "soup_count": 5}, \
				{"salad_count": 5, "stir_fry_count": 5, "soup_count": 1}, \
				{"salad_count": 2, "stir_fry_count": 2, "soup_count": 2} \
			] \
		}' | python3 -m json.tool --no-ensure-ascii
up:
	docker compose up -d --remove-orphans
down:
	docker compose down -v --remove-orphans