from pydantic_settings import BaseSettings
from pydantic import Field

class Settings(BaseSettings):
    app_env: str = Field(default="local", alias="APP_ENV")
    secret_key: str = Field(default="changeme", alias="SECRET_KEY")
    log_level: str = Field(default="INFO", alias="LOG_LEVEL")

    database_url: str = Field(alias="DATABASE_URL")
    redis_url: str = Field(alias="REDIS_URL")

    kafka_brokers: str = Field(alias="KAFKA_BROKERS")
    kafka_input_topic: str = Field(alias="KAFKA_INPUT_TOPIC")
    kafka_output_topic: str = Field(alias="KAFKA_OUTPUT_TOPIC")
    kafka_group_id: str = Field(alias="KAFKA_GROUP_ID")

    model_path: str = Field(alias="MODEL_PATH")
    model_threshold: float = Field(default=0.65, alias="MODEL_THRESHOLD")

    class Config:
        env_file = ".env"
        extra = "ignore"

settings = Settings()
