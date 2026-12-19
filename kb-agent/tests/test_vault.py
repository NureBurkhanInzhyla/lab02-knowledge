import pytest
from kb.vault import parse_note, resolve_note_path


def test_parse_note_properties_and_links(vault):
    file = vault / "Рівні" / "Системне тестування.md"

    note = parse_note(vault, file)

    assert note.title == "Системне тестування"

    assert "тестування" in note.tags
    assert "рівні-тестування" in note.tags

    assert "System Testing" in note.aliases

    assert "source" in note.properties
    assert "updated" in note.properties

    assert "Інтеграційне тестування" in note.links
    assert "Приймальне тестування" in note.links

    assert len(note.content_hash) == 64


def test_resolve_note_path_outside_vault(vault):
    with pytest.raises(ValueError):
        resolve_note_path(vault, "../../etc/passwd")