from pydantic_settings import BaseSettings , SettingsConfigDict

class Settings(BaseSettings):
    APP_NAME : str = "TechAssist RAG"
    APP_ENV : str
    DEBUG : bool
    API_V1_PREFIX : str

    DATABASE_URL : str

    SECRET_KEY : str
    ALGORITHM : str
    ACCESS_TOKEN_EXPIRE_MINUTES : int

    CHROMA_HOST : str
    CHROMA_PORT : int
    CHROMA_COLLECTION : str

    EMBEDDING_MODEL : str
    EMBEDDING_DEVICE : str

    GROQ_API_KEY : str
    GROQ_MODEL : str
    LLM_TEMPERATURE : str

    PDF_DIRECTORY : str
    PDF_FILENAME :str
    PROCESSED_DIRECTORY : str

    CHUNK_SIZE : int
    CHUNK_OVERLAP : int

    TOP_K : int

    LOG_LEVEL : str

    model_config = SettingsConfigDict(
        env_file = ".env",
        env_file_encoding = "utf-8",
        extra = "ignore"
    )

settings = Settings()