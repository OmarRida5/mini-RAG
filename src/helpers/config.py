from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env"
    )
    
    APP_NAME: str
    APP_VERSION: str
    OPENAI_API_KEY: str
    


def get_settings() -> Settings:
    return Settings()