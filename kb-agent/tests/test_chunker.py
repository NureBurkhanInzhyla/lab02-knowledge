
from kb.chunker import chunk_note
from kb.vault import parse_note


def test_chunk_note_by_headings(vault):
    note = parse_note(
        vault,
        vault / "Рівні" / "Системне тестування.md",
    )

    chunks = chunk_note(note)

    headings = [chunk.heading for chunk in chunks]

    assert "Системне тестування" in headings

    assert ("Системне тестування > Ключові положення" in headings)

    assert ("Системне тестування > Приклад" in headings)

    assert ("Системне тестування > Пов'язані нотатки" in headings)
