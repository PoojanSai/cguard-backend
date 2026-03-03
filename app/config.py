from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    DATABASE_URL: str
    SECRET_KEY: str
    ALGORITHM: str
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30  # default 30 min, can be overridden in .env

    class Config:
        env_file = ".env"

 
settings = Settings()
