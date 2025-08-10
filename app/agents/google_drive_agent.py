from __future__ import annotations


class GoogleDriveAgent:
    """Handle file uploads and downloads in Google Drive."""

    def upload_file(self, path: str, folder_id: str) -> str:
        """Upload a file and return its Drive ID."""
        return ""

    def download_file(self, file_id: str) -> bytes:
        """Download a file from Drive."""
        return b""

    def create_folder(self, name: str, parent_id: str | None = None) -> str:
        """Create a folder and return its ID."""
        return ""
