from unittest.mock import Mock, patch
import pytest
from app.user_service import UserService

@pytest.mark.service
def test_register_success(user_resource, mock_repository, mock_notifier):
    svc = UserService(mock_repository, mock_notifier)
    res = svc.register_user(user_resource["email"], user_resource["password"])
    assert res == {"id": 101, "email": "merchandiser@retail.io", "status": "registered"}

@pytest.mark.service
def test_register_duplicate(mock_repository):
    mock_repository.get_by_email.return_value = {"id": 1}
    svc = UserService(mock_repository, Mock())
    with pytest.raises(ValueError):
        svc.register_user("a@b.com", "ValidPass1")

@pytest.mark.service
def test_register_notify_fail(mock_repository):
    notifier = Mock()
    notifier.send_welcome_email.side_effect = RuntimeError("down")
    svc = UserService(mock_repository, notifier)
    with pytest.raises(RuntimeError):
        svc.register_user("a@b.com", "ValidPass1")

@pytest.mark.service
def test_register_default_notifier_patched(mock_repository):
    with patch("app.user_service.ExternalNotificationClient") as cls:
        cls.return_value.send_welcome_email.return_value = True
        svc = UserService(mock_repository)
        res = svc.register_user("a@b.com", "ValidPass1")
        assert res["status"] == "registered"
