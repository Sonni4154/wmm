from __future__ import annotations


class GoogleVoiceAgent:
    """Send and receive SMS notifications via Google Voice."""

    def send_sms(self, number: str, message: str) -> None:
        pass

    def receive_sms(self, payload: dict) -> None:
        pass
