from pydantic import BaseModel
from pathlib import Path
import os


class Settings(BaseModel):
    app_name: str = os.getenv("APP_NAME", "Skill Factory Enterprise")
    skill_base_path: Path = Path(os.getenv("SKILL_BASE_PATH", "skills"))
    registry_path: Path = Path(os.getenv("REGISTRY_PATH", "data/skills_registry.json"))
    llm_mode: str = os.getenv("LLM_MODE", "mock")


settings = Settings()
