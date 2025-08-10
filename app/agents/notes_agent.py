from __future__ import annotations

from typing import List


class NotesAgent:
    """CRUD operations for shared notes."""

    def create_note(self, text: str, owner: str) -> dict:
        return {"text": text, "owner": owner}

    def share_note(self, note_id: int, user: str) -> None:
        pass

    def delete_note(self, note_id: int) -> None:
        pass

    def list_notes(self) -> List[dict]:
        return []
