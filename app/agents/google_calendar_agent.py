from __future__ import annotations

from typing import List


class GoogleCalendarAgent:
    """Manage events across multiple Google Calendars."""

    def list_events(self, calendar_id: str) -> List[dict]:
        """Return events for a calendar."""
        return []

    def create_event(self, calendar_id: str, event: dict) -> None:
        pass

    def update_event(self, calendar_id: str, event_id: str, event: dict) -> None:
        pass

    def delete_event(self, calendar_id: str, event_id: str) -> None:
        pass
