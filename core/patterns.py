from pathlib import Path

BASE_PATH = Path(__file__).resolve().parent.parent / "prompts"

PATTERNS = {
    "Markdown Structured": BASE_PATH / "markdown_pattern.txt",
    "Chain of Thought": BASE_PATH / "chain_of_thought_pattern.txt",
    "Role & Constraint": BASE_PATH / "role_constraint_pattern.txt",
}

def load_pattern(pattern_name: str) -> str:
    path = PATTERNS.get(pattern_name)
    if not path or not path.exists():
        raise ValueError("Invalid prompt pattern selected.")
    return path.read_text(encoding="utf-8")
