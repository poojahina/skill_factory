from pydantic import BaseModel
from typing import List
from datetime import datetime
import uuid


class Skill(BaseModel):
    id: str
    name: str
    description: str
    tags: List[str]
    path: str
    version: str = "1.0.0"
    status: str = "ACTIVE"
    confidence_threshold: float = 0.75
    created_at: str

    @staticmethod
    def create(name: str, description: str, tags: List[str], path: str):
        return Skill(
            id=str(uuid.uuid4()),
            name=name,
            description=description,
            tags=tags,
            path=path,
            created_at=datetime.utcnow().isoformat()
        )
