"""Small local context selector for AI prompts.

This is a standalone example for testing Graphify indexing. It does not
connect to Claude or change Claude's token limits.
"""

import re


def select_context(query: str, passages: list[str], max_chars: int = 4000) -> str:
    """Return relevant passages within a character budget."""
    if max_chars < 0:
        raise ValueError("max_chars must be nonnegative")

    terms = set(re.findall(r"\w+", query.lower()))
    ranked = []
    for passage in passages:
        words = set(re.findall(r"\w+", passage.lower()))
        score = len(terms & words)
        if score:
            ranked.append((score, passage))

    ranked.sort(key=lambda item: item[0], reverse=True)
    selected = []
    remaining = max_chars
    for _, passage in ranked:
        cost = len(passage) + (2 if selected else 0)
        if cost <= remaining:
            selected.append(passage)
            remaining -= cost
    return "\n\n".join(selected)


if __name__ == "__main__":
    passages = [
        "Graphify indexes source code and its relationships.",
        "Claude can request relevant context from connected tools.",
        "A character budget is not an exact token count.",
    ]
    print(select_context("Graphify source code", passages))
