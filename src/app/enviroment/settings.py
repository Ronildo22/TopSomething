from pydantic_settings import BaseSettings, SettingsConfigDict

# ENV = os.getenv("ENV")


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file='.env.dev', env_file_encoding='utf-8', extra='ignore'
    )
    DATABASE_URL: str
    # POSTGRES_USER: str
    # POSTGRES_PASSWORD: str
    # POSTGRES_DB: str
    # POSTGRES_HOST: str

    # def database_url(cls) -> str:
    #     return (
    #         f"postgresql+psycopg2://{cls.POSTGRES_USER}:{cls.POSTGRES_PASSWORD}"
    #         f"@{cls.POSTGRES_HOST}:5432/{cls.POSTGRES_DB}"
    #     )
