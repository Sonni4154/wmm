from __future__ import annotations

from typing import List


class GoogleSheetsAgent:
    """Read and write business data in Google Sheets."""

    def read_sheet(self, spreadsheet_id: str, range_: str) -> List[List[str]]:
        return []

    def write_sheet(self, spreadsheet_id: str, range_: str, values: List[List[str]]) -> None:
        pass

    def update_master_data(self) -> None:
        pass
