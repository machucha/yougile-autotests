import os
from dataclasses import dataclass
from dotenv import load_dotenv

# Загружаем переменные из .env в окружение процесса
load_dotenv()


@dataclass(frozen=True)
class Settings:
    """Настройки проекта, считанные из .env."""
    api_url: str
    login: str
    password: str
    company_id: str
    ui_url: str


settings = Settings(
    api_url=os.getenv("YOUGILE_API_URL", "https://yougile.com/api-v2"),
    login=os.getenv("YOUGILE_LOGIN", ""),
    password=os.getenv("YOUGILE_PASSWORD", ""),
    company_id=os.getenv("YOUGILE_COMPANY_ID", ""),
    ui_url=os.getenv("YOUGILE_UI_URL", "https://yougile.com"),
)