from __future__ import annotations

from typing import List


class JotFormAgent:
    """Handle Hours & Materials submissions from JotForm."""

    def fetch_submissions(self) -> List[dict]:
        """Retrieve new JotForm submissions."""
        return []

    def process_submission(self, submission: dict) -> None:
        """Map submission fields to models and persist."""
        pass

    def sync_to_quickbooks(self) -> None:
        """Create or update QuickBooks records based on submissions."""
        pass
