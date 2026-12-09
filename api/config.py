from pydantic import Field
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    # ※ .env の全てのキーを記載しないとエラーになる、読み込みたくないキーがある場合は、.env ファイルを分けるなどで対応
    model_path: str = Field(validation_alias="MODEL_PATH")
    input_csv: str = Field(validation_alias="INPUT_CSV")

# 生成時に設定を指定(.env もここで指定)することで、SettingsConfigDic を使用しないようにする
# (class Settings 内で model_config = SettingsConfigDict(...) とすると外部から参照できるので、それを防ぐため) 
settings = Settings(
	_env_file=".env",
	_env_file_encoding="utf-8"
)