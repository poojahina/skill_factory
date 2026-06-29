from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any


class WorkflowRequest(BaseModel):
    user_request: str = Field(..., min_length=5)
    domain: Optional[str] = None
    tenant_id: Optional[str] = "default"


class SkillMatchResult(BaseModel):
    matched_skill_id: Optional[str] = None
    matched_skill_name: Optional[str] = None
    confidence: float
    create_new_skill: bool
    reason: str


class SkillCreateResult(BaseModel):
    skill_id: str
    name: str
    description: str
    path: str
    tags: List[str]
    status: str = "ACTIVE"


class SkillExecutionResult(BaseModel):
    skill_used: str
    skill_path: str
    response: Dict[str, Any]
