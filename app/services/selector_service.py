from app.infrastructure.llm_client import LLMClient
from app.repositories.skill_repository import SkillRepository
from app.domain.schemas import SkillMatchResult


class SelectorService:
    def __init__(self, repository: SkillRepository, llm_client: LLMClient):
        self.repository = repository
        self.llm_client = llm_client

    def select_skill(self, user_request: str) -> SkillMatchResult:
        skills = self.repository.get_all()
        result = self.llm_client.select_skill(user_request, skills)
        return SkillMatchResult(**result)
