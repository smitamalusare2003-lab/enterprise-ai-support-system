
import os

class Settings:
    PROJECT_NAME = "Enterprise AI Support & Automation System"
    VERSION = "1.0.0"
    DATABASE_URL = os.getenv(
        "DATABASE_URL",
        "sqlite:///./ai_support.db"
    )

settings = Settings()
