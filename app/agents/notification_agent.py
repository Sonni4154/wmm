from __future__ import annotations


class NotificationAgent:
    """Send email and SMS notifications."""

    def send_email(self, to_address: str, subject: str, body: str) -> None:
        pass

    def send_sms(self, number: str, message: str) -> None:
        pass
