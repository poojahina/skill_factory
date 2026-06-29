import re
import json


class LLMClient:
    """
    Mock LLM client for local development.
    Replace this later with Claude/OpenAI/Azure OpenAI.
    """

    def select_skill(self, user_request: str, skills: list) -> dict:
        request_words = set(re.findall(r"[a-zA-Z0-9]+", user_request.lower()))

        best_skill = None
        best_score = 0.0

        for skill in skills:
            searchable = " ".join([
                skill.get("name", ""),
                skill.get("description", ""),
                " ".join(skill.get("tags", []))
            ]).lower()

            skill_words = set(re.findall(r"[a-zA-Z0-9]+", searchable))
            overlap = request_words.intersection(skill_words)

            score = len(overlap) / max(len(request_words), 1)

            if score > best_score:
                best_score = score
                best_skill = skill

        if best_skill and best_score >= 0.20:
            return {
                "matched_skill_id": best_skill["id"],
                "matched_skill_name": best_skill["name"],
                "confidence": round(min(best_score + 0.55, 0.95), 2),
                "create_new_skill": False,
                "reason": "Existing skill matched using keyword similarity."
            }

        return {
            "matched_skill_id": None,
            "matched_skill_name": None,
            "confidence": round(best_score, 2),
            "create_new_skill": True,
            "reason": "No strong existing skill found."
        }

    def generate_skill(self, user_request: str) -> dict:
        normalized = re.sub(r"[^a-zA-Z0-9]+", "-", user_request.lower()).strip("-")
        name = "-".join(normalized.split("-")[:6]) or "generated-skill"

        tags = []
        for keyword in ["azure", "rag", "agent", "agentic", "mcp", "devops", "aws", "retail", "workflow"]:
            if keyword in user_request.lower():
                tags.append(keyword)

        if not tags:
            tags = ["workflow", "enterprise"]

        description = f"Handles enterprise workflow for: {user_request[:120]}"

        skill_md = f"""---
name: {name}
description: {description}
---

# {name.replace('-', ' ').title()}

## When to Use

Use this skill when the user asks for this type of enterprise workflow:

{user_request}

## Inputs Expected

- Business objective
- Domain
- Required systems
- Non-functional requirements
- Security constraints
- Output format required

## Workflow

1. Understand the business requirement.
2. Identify actors, systems, data sources and target outputs.
3. Identify reusable enterprise patterns.
4. Define the high-level architecture.
5. Define the low-level components.
6. Define APIs, tools, events, queues and storage.
7. Add security, compliance and guardrails.
8. Add observability, audit and monitoring.
9. Define deployment approach.
10. Define risks, assumptions and testing strategy.

## Output Format

Always return:

1. Business process flow
2. Component architecture
3. Data flow
4. API contracts
5. Execution sequence
6. Security and guardrails
7. Deployment plan
8. Testing plan
9. Risks and assumptions

## Quality Rules

- Make the solution enterprise-ready.
- Avoid vague components.
- Mention concrete services/tools when possible.
- Include validation and failure handling.
- Prefer reusable patterns over one-time logic.

## Security Rules

- Do not expose secrets.
- Do not generate destructive commands without approval.
- Validate all generated files before activation.
- Keep generated skills versioned and auditable.

## Example Request

{user_request}

## Example Response

Return a structured architecture and implementation plan for the requested enterprise workflow.
"""

        return {
            "name": name,
            "description": description,
            "tags": tags,
            "skill_md": skill_md
        }
