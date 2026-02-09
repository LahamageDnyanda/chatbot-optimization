# backend/prompts.py
from typing import List
from .llm_adapter import SYSTEM_PROMPT

def build_prompt(system_prompt: str, history: List[dict], retrieved_snippets: List[str], user_message: str) -> str:
    """
    Compose a final prompt to send to the LLM.
    history: list of {"role":"user"|"bot", "text": "..."}
    retrieved_snippets: list of context strings from memory
    """
    parts = [system_prompt.strip()]
    if retrieved_snippets:
        parts.append("\n# Relevant past information (use this to answer):\n")
        for idx,s in enumerate(retrieved_snippets):
            parts.append(f"[{idx+1}] {s}")
    parts.append("\n# Conversation:\n")
    for m in history:
        role = "User" if m["role"] == "user" else "Assistant"
        parts.append(f"{role}: {m['text']}")
    parts.append(f"User: {user_message}")
    parts.append("\nAssistant:")
    return "\n".join(parts)

def sanitize_response(resp: str) -> str:
    # Guard: remove mentions of model/provider names
    forbidden = ["chatgpt", "openai", "gemini", "anthropic"]
    lower = resp.lower()
    for f in forbidden:
        if f in lower:
            # replace occurrences
            resp = resp.replace(f, "the system")
            resp = resp.replace(f.capitalize(), "the system")
    return resp
