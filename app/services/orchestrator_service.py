from app.domain.schemas import WorkflowRequest


class OrchestratorService:
    def __init__(self, selector, factory, validator, executor, repository):
        self.selector = selector
        self.factory = factory
        self.validator = validator
        self.executor = executor
        self.repository = repository

    def handle_workflow(self, request: WorkflowRequest) -> dict:
        match = self.selector.select_skill(request.user_request)

        if match.create_new_skill:
            new_skill = self.factory.create_skill(request.user_request)
            self.validator.validate(new_skill.path)
            saved_skill = self.repository.save(new_skill)

            execution = self.executor.execute(saved_skill, request.user_request)

            return {
                "decision": "NEW_SKILL_CREATED",
                "match": match.model_dump(),
                "skill": saved_skill,
                "execution": execution
            }

        existing_skill = self.repository.get_by_id(match.matched_skill_id)
        execution = self.executor.execute(existing_skill, request.user_request)

        return {
            "decision": "EXISTING_SKILL_USED",
            "match": match.model_dump(),
            "skill": existing_skill,
            "execution": execution
        }
