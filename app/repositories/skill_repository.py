import json
from pathlib import Path
from app.core.config import settings
from app.domain.models import Skill


class SkillRepository:
    def __init__(self):
        self.registry_path = settings.registry_path
        self.registry_path.parent.mkdir(parents=True, exist_ok=True)
        if not self.registry_path.exists():
            self.registry_path.write_text("[]", encoding="utf-8")

    def get_all(self) -> list:
        return json.loads(self.registry_path.read_text(encoding="utf-8"))

    def get_by_id(self, skill_id: str) -> dict:
        for skill in self.get_all():
            if skill["id"] == skill_id:
                return skill
        raise ValueError(f"Skill not found: {skill_id}")

    def get_by_name(self, name: str):
        for skill in self.get_all():
            if skill["name"] == name:
                return skill
        return None

    def save(self, skill: Skill) -> dict:
        skills = self.get_all()

        existing = self.get_by_name(skill.name)
        if existing:
            return existing

        skills.append(skill.model_dump())
        self.registry_path.write_text(json.dumps(skills, indent=2), encoding="utf-8")
        return skill.model_dump()
