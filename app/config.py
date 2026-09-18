from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    evolution_api_url: str = "http://localhost:8080"
    evolution_api_key: str = ""
    evolution_instance: str = "rapidtruth"

    # WhatsApp provider: "evolution" (self-hosted) or "cloud" (Meta Cloud API)
    whatsapp_provider: str = "evolution"
    whatsapp_cloud_token: str = ""
    whatsapp_phone_number_id: str = ""
    whatsapp_verify_token: str = "rapidtruth_verify"
    whatsapp_graph_version: str = "v21.0"

    database_url: str = "postgresql+asyncpg://rapidtruth:rapidtruth@localhost:5432/rapidtruth"

    bert_model_path: str = "ml/model_output"
    bert_base_model: str = "bert-base-multilingual-cased"

    faiss_index_path: str = "data/faiss.index"
    virality_threshold: float = 0.85

    app_host: str = "0.0.0.0"
    app_port: int = 8000
    debug: bool = True
    test_mode: bool = True  # demo mode: bot replies to "Message Yourself" (reliable on v1.8.2)
    whatsapp_self_number: str = "60173556920"  # dedicated deployment number (TEST_MODE @lid fallback)

    class Config:
        env_file = ".env"


settings = Settings()
