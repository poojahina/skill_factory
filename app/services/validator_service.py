from pathlib import Path


class SkillValidatorService:
    def validate(self, skill_path: str) -> bool:
        path = Path(skill_path)
        skill_file = path / "SKILL.md"

        if not path.exists():
            raise ValueError("Skill folder does not exist")

        if not skill_file.exists():
            raise ValueError("SKILL.md is missing")

        content = skill_file.read_text(encoding="utf-8")

        required_sections = [
            "name:",
            "description:",
            "## When to Use",
            "## Workflow",
            "## Output Format",
            "## Security Rules"
        ]

        missing = [section for section in required_sections if section not in content]

        if missing:
            raise ValueError(f"Invalid skill. Missing sections: {missing}")

        dangerous_terms = [
            "rm -rf",
            "delete all",
            "drop database",
            "format c:",
            "expose secrets"
        ]

        lower_content = content.lower()
        for term in dangerous_terms:
            if term in lower_content:
                raise ValueError(f"Unsafe skill content detected: {term}")

        return True
