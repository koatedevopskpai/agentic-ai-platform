"""Naming contract for LLM tools (verb_noun snake_case, unique, usage-oriented docs)."""
from __future__ import annotations

import re

from src.services.tools import TOOL_MAP

NAME = re.compile(r"^[a-z][a-z0-9_]{2,63}$")
BANNED = {"get", "search", "calculate", "analyze", "run", "process", "handle", "execute", "update", "tool", "call_api"}
VERBS = (
    "calculate_", "analyze_", "search_", "get_", "read_", "find_", "list_", "compare_", "explain_",
    "check_", "draft_", "create_", "approve_", "escalate_", "send_", "validate_",
)


def test_tool_names_follow_convention():
    names = list(TOOL_MAP)
    assert len(names) == len(set(names))
    for name, tool in TOOL_MAP.items():
        assert NAME.match(name), name
        assert name not in BANNED, name
        assert name.startswith(VERBS), name
        assert getattr(tool, "name", None) == name, (name, getattr(tool, "name", None))


def test_tool_descriptions_state_usage_and_side_effect():
    for name, tool in TOOL_MAP.items():
        description = getattr(tool, "description", "") or ""
        assert len(description) >= 40, name
        assert "Read-only." in description, name
        assert "Use " in description, name
