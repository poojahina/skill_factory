from fastapi import FastAPI
from app.api.routes.workflow_routes import router as workflow_router
from app.api.routes.skill_routes import router as skill_router

app = FastAPI(title="Skill Factory Enterprise")

app.include_router(workflow_router, prefix="/workflow", tags=["Workflow"])
app.include_router(skill_router, prefix="/skills", tags=["Skills"])


@app.get("/")
def root():
    return {
        "message": "Skill Factory Enterprise is running",
        "docs": "/docs"
    }
