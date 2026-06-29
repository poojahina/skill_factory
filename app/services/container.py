from app.infrastructure.llm_client import LLMClient
from app.infrastructure.storage import SkillStorage
from app.repositories.skill_repository import SkillRepository
from app.services.selector_service import SelectorService
from app.services.factory_service import SkillFactoryService
from app.services.validator_service import SkillValidatorService
from app.services.executor_service import SkillExecutorService
from app.services.orchestrator_service import OrchestratorService


repository = SkillRepository()
llm_client = LLMClient()
storage = SkillStorage()

selector_service = SelectorService(repository, llm_client)
factory_service = SkillFactoryService(llm_client, storage)
validator_service = SkillValidatorService()
executor_service = SkillExecutorService(storage)

orchestrator_service = OrchestratorService(
    selector=selector_service,
    factory=factory_service,
    validator=validator_service,
    executor=executor_service,
    repository=repository
)
