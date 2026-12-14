import jwt

from app.core.config import settings
from app.core.security import (
    create_access_token,
    decode_access_token,
    hash_password,
    verify_password,
)


def test_password_hash_roundtrip():
    hashed = hash_password("secret123")

    assert hashed != "secret123"
    assert verify_password("secret123", hashed) is True
    assert verify_password("wrong", hashed) is False


def test_token_roundtrip():
    token = create_access_token("user-123")

    assert decode_access_token(token) == "user-123"


def test_tampered_token_is_rejected():
    token = create_access_token("user-123")
    tampered = token[:-1] + ("a" if token[-1] != "a" else "b")

    assert decode_access_token(tampered) is None


def test_token_with_wrong_secret_is_rejected():
    forged = jwt.encode({"sub": "user-123"}, "this-is-a-long-but-wrong-secret-key-1234567890", algorithm="HS256")

    assert decode_access_token(forged) is None


def test_expired_token_is_rejected():
    expired = jwt.encode(
        {"sub": "user-123", "exp": 1},
        settings.secret_key,
        algorithm=settings.jwt_algorithm,
    )

    assert decode_access_token(expired) is None