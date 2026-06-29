from pathlib import Path
from app.core.config import settings


class SkillStorage:
    def __init__(self):
        self.base_path = settings.skill_base_path
        self.base_path.mkdir(parents=True, exist_ok=True)

    def write_skill(self, name: str, skill_md: str) -> str:
        safe_name = name.strip().lower().replace(" ", "-")
        skill_dir = self.base_path / safe_name
        skill_dir.mkdir(parents=True, exist_ok=True)

        skill_file = skill_dir / "SKILL.md"
        skill_file.write_text(skill_md, encoding="utf-8")

        return str(skill_dir)

    def read_skill(self, path: str) -> str:
        skill_file = Path(path) / "SKILL.md"
        return skill_file.read_text(encoding="utf-8")
