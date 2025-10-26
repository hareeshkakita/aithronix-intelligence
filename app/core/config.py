from pydantic import BaseSettings

class Settings(BaseSettings):
    KAFKA_BROKER: str = "localhost:9092"
    KAFKA_GROUP: str = "ai-intelligence-group"
    OPENAI_API_KEY: str = ""
    MODEL_NAME: str = "gpt-4o-mini"
    REDIS_URL: str = "redis://localhost:6379"

    class Config:
        env_file = ".env"

settings = Settings()
