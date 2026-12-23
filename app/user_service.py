from typing import Any, Protocol
from app.validators import validate_email, validate_password


class UserRepository(Protocol):
    def get_by_email(self, email: str) -> dict[str, Any] | None: ...
    def save(self, user: dict[str, Any]) -> dict[str, Any]: ...


class ExternalNotificationClient:
    def send_welcome_email(self, email: str) -> bool:
        raise NotImplementedError("External notification client not wired")


class UserService:
    def __init__(
        self,
        repository: UserRepository,
        notifier: ExternalNotificationClient | None = None,
    ) -> None:
        self.repository = repository
        self.notifier = notifier or ExternalNotificationClient()

    def register_user(self, email: str, password: str) -> dict[str, Any]:
        normalized_email = validate_email(email)
        valid_password = validate_password(password)

        existing = self.repository.get_by_email(normalized_email)
        if existing is not None:
            raise ValueError("User with this email already exists")

        created = self.repository.save(
            {
                "email": normalized_email,
                "password": valid_password,
            }
        )

        try:
            self.notifier.send_welcome_email(normalized_email)
        except Exception as exc:
            raise RuntimeError("Failed to send welcome notification") from exc

        return {
            "id": created["id"],
            "email": created["email"],
            "status": "registered",
        }