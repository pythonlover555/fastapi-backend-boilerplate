from pydantic import ConfigDict
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    API_PREFIX: str = "/api"
    PROJECT_NAME: str = "Travel Buddy"

    model_config = ConfigDict(case_sensitive=True)


settings = Settings()
