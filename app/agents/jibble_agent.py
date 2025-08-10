from __future__ import annotations

from typing import List


class JibbleAgent:
    """Interact with the Jibble time tracking API."""

    def clock_in(self, user_id: str) -> None:
        """Record a clock-in event."""
        pass

    def clock_out(self, user_id: str) -> None:
        """Record a clock-out event."""
        pass

    def fetch_timesheets(self) -> List[dict]:
        """Fetch employee timesheets."""
        return []

    def sync_to_db(self) -> None:
        """Persist fetched timesheets to the database."""
        pass
