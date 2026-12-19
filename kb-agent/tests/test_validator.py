import pytest

from agent.errors import DecisionError
from agent.validator import validate_decision

def test_valid_search():
    validate_decision({
        "action": "search_knowledge",
        "arguments": {
            "query": "Класи еквівалентності",
            "tag": "тест-дизайн",
        },
    })


def test_valid_read_note():
    validate_decision({
        "action": "read_note",
        "arguments": {
            "path": "Рівні/Системне тестування.md"
        },
    })


@pytest.mark.parametrize("decision", [
    {"action": "delete_files", "arguments": {}},
    {"action": "search_knowledge", "arguments": {}},
    {"action": "search_knowledge", "arguments": {"query": 42}},
    {"action": "finish"},
])

def test_invalid_decisions(decision):
    with pytest.raises(DecisionError):
        validate_decision(decision)