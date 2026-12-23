from unittest.mock import MagicMock
import pytest

@pytest.fixture(scope="session")
def session_test_context():
    return {"env": "test"}

@pytest.fixture(scope="package")
def package_suite_config():
    return {"domain": "retail.example.com"}

@pytest.fixture(scope="module")
def module_shared_seed():
    return ["SKU-001"]

@pytest.fixture(scope="class")
def class_lifecycle_tracker():
    return []

@pytest.fixture
def user_resource():
    return {"email": "Merchandiser@Retail.IO", "password": "ShelfPassword1", "initialized": True, "cleaned": False}

@pytest.fixture
def mock_repository():
    repo = MagicMock()
    repo.get_by_email.return_value = None
    repo.save.side_effect = lambda u: {"id": 101, **u}
    return repo

@pytest.fixture
def mock_notifier():
    notifier = MagicMock()
    notifier.send_welcome_email.return_value = True
    return notifier
