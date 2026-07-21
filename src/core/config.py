from pydantic_settings import SettingsConfigDict, BaseSettings
from dotenv import load_dotenv
load_dotenv()

class Settings(BaseSettings):
    DATABASE_URL: str
    REDIS_URL: str
    SECRET_KEY: str
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60

    postgres_user: str = "postgres"
    postgres_password: str = ''
    postgres_db: str = "flowershop"
    postgres_port: str = "5432"
    model_config = SettingsConfigDict(
        env_file='.env',
        extra='ignore'
    )

settings = Settings()

class RedisKeys:
    FLOWERS_CATALOG = 'flowers:catalog'