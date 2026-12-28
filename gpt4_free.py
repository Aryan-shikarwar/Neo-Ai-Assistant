"""Text-only response adapter for the NEO prototype.

Model responses are untrusted. This module does not extract or execute Python
code returned by a model.
"""

from __future__ import annotations

from typing import Iterable

import g4f

SYSTEM_PROMPT = (
    "You are NEO, a desktop-assistant prototype. Respond with concise, "
    "plain-language guidance. Never output executable Python or shell commands. "
    "The host application treats model output strictly as text."
)


def GPT(*parts: str) -> str:
    """Return a plain-text model response without executing generated content."""
    if not parts or not all(isinstance(part, str) for part in parts):
        raise ValueError("Provide at least one text prompt.")
    prompt = " ".join(parts).strip()
    if not prompt:
        raise ValueError("The prompt cannot be empty.")

    response: Iterable[str] = g4f.ChatCompletion.create(
        model="gpt-4-32k-0613",
        provider=g4f.Provider.GPTalk,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": prompt},
        ],
        stream=True,
    )
    return "".join(str(chunk) for chunk in response if chunk).strip()
