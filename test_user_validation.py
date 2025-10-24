import pytest
from user_validation import UserValidation as UV


@pytest.mark.parametrize("email,expected", [
    ("user@example.com", True),
    ("userexample.com", False),
    ("user@", False),
    ("user@mail.c", False),
    ("user@mail.company.com", True),
    ("ramy.gomaa_21@mail.co", True),
    ("USER@MAIL.COM", True),
    ("user name@mail.com", False),
    ("", False),
    (None, False),
])
def test_validate_email(email, expected):
    assert UV.validate_email(email) == expected


@pytest.mark.parametrize("username,expected", [
    ("ramy_gomaa", True),
    ("ab", False),
    ("ramygomaaisaverylongusername", False),
    ("ramy gomaa", False),
    ("ramy@123", False),
    ("ramy123", True),
    ("", False),
    (None, False),
])
def test_validate_username(username, expected):
    assert UV.validate_username(username) == expected


@pytest.mark.parametrize("phone,expected", [
    ("01012345678", True),
    ("01234567890", True),
    ("01198765432", True),
    ("01555555555", True),
    ("201012345678", True),
    ("201234567890", True),
    ("01812345678", False),
    ("0101234567", False),
    ("010123456789", False),
    ("01012abc678", False),
    ("", False),
    (None, False),
])
def test_validate_phone_number(phone, expected):
    assert UV.validate_phone_number(phone) == expected


@pytest.mark.parametrize("nid,expected", [
    ("29812251234567", True),
    ("2981225123456", False),
    ("298122512345678", False),
    ("2981225AB34567", False),
    ("19812251234567", False),
    ("29813251234567", False),
    ("29812323234567", False),
    ("29812380034567", False),
    ("", False),
    (None, False),
])
def test_validate_national_id(nid, expected):
    assert UV.validate_national_id(nid) == expected
