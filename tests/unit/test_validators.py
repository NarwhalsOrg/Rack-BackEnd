import pytest
from app.validators import validate_email, validate_password

@pytest.mark.unit
def test_validators_valid():
    assert validate_email("  User@Example.COM ") == "user@example.com"
    assert validate_password("ValidPass1") == "ValidPass1"

@pytest.mark.unit
@pytest.mark.parametrize("bad_email", ["", "nope", None])
def test_invalid_email(bad_email):
    with pytest.raises(ValueError):
        validate_email(bad_email)

@pytest.mark.unit
@pytest.mark.parametrize("bad_pw", ["", "short1A", "alllower1", "ALLUPPER1", "NoDigits", None])
def test_invalid_password(bad_pw):
    with pytest.raises(ValueError):
        validate_password(bad_pw)
