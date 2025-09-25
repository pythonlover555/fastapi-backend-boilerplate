from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    API_PREFIX: str = "/api"
    PROJECT_NAME: str = "Travel Buddy"

    class Config:
        case_sensitive = True


settings = Settings()
