from __future__ import annotations

from datetime import timedelta
from typing import Optional

from auth import authenticate_user, create_access_token


class AuthAgent:
    """Manage employee authentication and token generation."""

    def login(self, username: str, password: str) -> Optional[str]:
        user = authenticate_user(username, password)
        if not user:
            return None
        return create_access_token(data={"sub": user["username"]}, expires_delta=timedelta(minutes=30))

    def logout(self, token: str) -> None:
        """Placeholder for logout or token revocation."""
        pass
