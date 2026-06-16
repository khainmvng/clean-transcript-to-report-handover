"""Route A — single-file analyzer.

Injects the user's objectives/context + the transcript into the chosen type's Brain
prompt, calls the LLM for schema-validated JSON, and returns it as a plain dict ready
for the renderer.
"""
from app.brain_schema import BRAIN_SCHEMA
from app.llm import call_structured
from app.prompt_loader import load_brain_prompt, fill_user


def analyze_single(client, model, *, type: str, transcript_text: str,
                   objectives: str, context: str = "") -> dict:
    system, user_template = load_brain_prompt(type)
    user = fill_user(type, user_template, objectives=objectives,
                     context=context, transcript=transcript_text)
    result = call_structured(client, model, system, user, BRAIN_SCHEMA[type],
                             temperature=0.0, thinking=False)
    return result.model_dump()
