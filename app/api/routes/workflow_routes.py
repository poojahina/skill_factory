from fastapi import APIRouter
from app.domain.schemas import WorkflowRequest
from app.services.container import orchestrator_service

router = APIRouter()


@router.post("/run")
def run_workflow(request: WorkflowRequest):
    return orchestrator_service.handle_workflow(request)
