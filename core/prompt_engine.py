import streamlit as st
from groq import Groq
from core.patterns import load_pattern
from pathlib import Path

SYSTEM_PROMPT_PATH = Path(__file__).resolve().parent.parent / "prompts" / "system_base.txt"

def load_system_prompt() -> str:
    return SYSTEM_PROMPT_PATH.read_text(encoding="utf-8")

def generate_prompt(
    raw_prompt: str,
    pattern_name: str,
    role: str | None,
    variations: int
) -> list[str]:

    api_key = st.secrets.get("GROQ_API_KEY")
    if not api_key:
        return ["❌ GROQ_API_KEY not found."]

    client = Groq(api_key=api_key)

    system_prompt = load_system_prompt()
    pattern_template = load_pattern(pattern_name)

    formatted_prompt = pattern_template.replace("{{RAW_PROMPT}}", raw_prompt)

    if "{{ROLE}}" in formatted_prompt:
        formatted_prompt = formatted_prompt.replace(
            "{{ROLE}}", role if role else "Not specified"
        )

    outputs = []

    for _ in range(variations):
        try:
            response = client.chat.completions.create(
                model="llama-3.1-8b-instant",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": formatted_prompt},
                ],
                temperature=0.4,
                max_tokens=600,
            )

            outputs.append(response.choices[0].message.content.strip())

        except Exception as e:
            outputs.append(f"⚠️ Error: {str(e)}")

    return outputs
