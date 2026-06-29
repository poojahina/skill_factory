from app.infrastructure.storage import SkillStorage


class SkillExecutorService:
    def __init__(self, storage: SkillStorage):
        self.storage = storage

    def execute(self, skill: dict, user_request: str) -> dict:
        skill_content = self.storage.read_skill(skill["path"])

        return {
            "skill_used": skill["name"],
            "skill_path": skill["path"],
            "response": {
                "message": "Skill selected and loaded successfully.",
                "user_request": user_request,
                "loaded_skill_preview": skill_content[:1000]
            }
        }
