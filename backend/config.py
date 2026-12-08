from pydantic_settings import BaseSettings,SettingsConfigDict


class Settings(BaseSettings):
    GROQ_API_KEY:str
    GROQ_MODEL:str='openai/gpt-oss-20b'
    MAX_INPUT_CHARS: int =5000

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore",
    ) 


settings = Settings()    