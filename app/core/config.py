from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    DATABASE_URL:str
    LOG_FILE:str
    LOG_LEVEL:str
    MAIL_USERNAME:str
    MAIL_PASSWORD:str
    MAIL_SERVER:str
    MAIL_PORT:int
    MAIL_FROM:str
    MAIL_STARTTLS:bool
    MAIL_SSL_TLS:bool
    USE_CREDENTIALS:bool
    VALIDATE_CERTS:bool





    model_config=SettingsConfigDict(
        env_file=".env",
        extra = "ignore"
    ) 

settings = Settings()





