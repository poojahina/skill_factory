from fastapi import APIRouter
from app.services.container import repository, validator_service

router = APIRouter()


@router.get("/")
def list_skills():
    return repository.get_all()


@router.get("/{skill_id}")
def get_skill(skill_id: str):
    return repository.get_by_id(skill_id)


@router.post("/{skill_id}/validate")
def validate_skill(skill_id: str):
    skill = repository.get_by_id(skill_id)
    result = validator_service.validate(skill["path"])
    return {
        "skill_id": skill_id,
        "valid": result
    }
