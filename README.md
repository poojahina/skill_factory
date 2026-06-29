# Skill Factory Enterprise

Enterprise-style Claude Skills Factory demo.

## What it does

1. Accepts a workflow request.
2. Checks the skill registry.
3. Selects an existing skill if confidence is high.
4. Creates a new skill if no good skill exists.
5. Validates the generated `SKILL.md`.
6. Registers the skill.
7. Executes using the selected/generated skill.

## Run

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## Test

Open:

```text
http://127.0.0.1:8000/docs
```

Use:

```http
POST /workflow/run
```

Sample body:

```json
{
  "user_request": "Create an enterprise Azure RAG architecture with AI Search and Document Intelligence",
  "domain": "azure",
  "tenant_id": "default"
}
```
