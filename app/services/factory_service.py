from app.infrastructure.llm_client import LLMClient
from app.infrastructure.storage import SkillStorage
from app.domain.models import Skill


class SkillFactoryService:
    def __init__(self, llm_client: LLMClient, storage: SkillStorage):
        self.llm_client = llm_client
        self.storage = storage

    def create_skill(self, user_request: str) -> Skill:
        generated = self.llm_client.generate_skill(user_request)

        path = self.storage.write_skill(
            generated["name"],
            generated["skill_md"]
        )

        return Skill.create(
            name=generated["name"],
            description=generated["description"],
            tags=generated["tags"],
            path=path
        )
