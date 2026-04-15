"""
Конфигурация приложения
"""
import os
import logging
import sys
from pydantic_settings import BaseSettings
from dotenv import load_dotenv

load_dotenv()

# === Настройка логирования ===
def setup_logging():
    """Настройка логирования для всего приложения"""
    log_format = "%(asctime)s | %(levelname)-8s | %(name)-25s | %(message)s"
    date_format = "%Y-%m-%d %H:%M:%S"
    
    # Основной логгер
    logging.basicConfig(
        level=logging.INFO,
        format=log_format,
        datefmt=date_format,
        handlers=[
            logging.StreamHandler(sys.stdout)
        ]
    )
    
    # Уменьшаем логи от сторонних библиотек
    logging.getLogger("httpx").setLevel(logging.WARNING)
    logging.getLogger("httpcore").setLevel(logging.WARNING)
    logging.getLogger("openai").setLevel(logging.WARNING)
    logging.getLogger("urllib3").setLevel(logging.WARNING)
    logging.getLogger("selenium").setLevel(logging.WARNING)
    logging.getLogger("WDM").setLevel(logging.WARNING)
    
    return logging.getLogger("competitor_monitor")

# Инициализация логгера
logger = setup_logging()


class Settings(BaseSettings):
    """Настройки приложения"""

    # ProxyAPI (OpenAI-совместимый)
    proxy_api_key: str = os.getenv("PROXY_API_KEY", "")
    proxy_api_base_url: str = "https://api.proxyapi.ru/openai/v1"
    openai_model: str = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
    openai_vision_model: str = os.getenv("OPENAI_VISION_MODEL", "gpt-4o-mini")

    # OpenRouter
    openrouter_api_key: str = os.getenv("OpenRo_API_KEY", "")
    openrouter_api_base_url: str = "https://openrouter.ai/api/v1"
    openrouter_model: str = os.getenv("OpenRouter_MODEL", "deepseek-r1:free")
    openrouter_vision_model: str = os.getenv("OpenRouter_VISION_MODEL", "llama-3.2-90b-vision-instruct:free")

    # Выбор провайдера (proxyapi или openrouter)
    ai_provider: str = os.getenv("AI_PROVIDER", "proxyapi")

    # Доступные бесплатные модели OpenRouter
    openrouter_free_models: dict = {
        "text": [
            "deepseek-r1:free",
            "google/gemma-2-9b-it:free",
            "meta-llama/llama-3-8b-instruct:free",
            "mistralai/mistral-7b-instruct:free",
            "openchat/openchat-7b:free",
            "nousresearch/nous-capybara-7b:free",
            "sophosympatheia/midnight-rose-70b:free",
            "qwen-2-7b-instruct:free"
        ],
        "vision": [
            "google/gemma-4-31b-it:free",
            "google/gemma-3-27b-it:free",
            "google/gemma-3-12b-it:free",
            "google/gemma-3-4b-it:free",
            "nvidia/nemotron-nano-12b-2-vl:free",
            "llama-3.2-90b-vision-instruct:free",
            "llava-1.5-7b-hf:free",
            "mistralai/pixtral-12b:free"
        ]
    }

    # Доступные модели ProxyAPI
    proxyapi_models: dict = {
        "text": ["gpt-4o", "gpt-4o-mini", "gpt-4-turbo", "gpt-3.5-turbo"],
        "vision": ["gpt-4o", "gpt-4o-mini", "gpt-4-turbo"]
    }

    # API
    api_host: str = "0.0.0.0"
    api_port: int = 8000

    # История
    history_file: str = "history.json"
    max_history_items: int = 10

    # Парсер
    parser_timeout: int = 10
    parser_user_agent: str = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"

    class Config:
        env_file = ".env"
        extra = "ignore"


settings = Settings()

