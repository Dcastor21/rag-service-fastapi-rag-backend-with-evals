"""JWT creation and verification helpers."""

from datetime import datetime, timedelta, timezone
from typing import Any

from jose import JWTError, jwt

from app.config import get_settings


def create_access_token(subject: str, expires_delta: timedelta | None = None) -> str:
    """Encode a JWT access token for *subject* (typically a user ID).

    Args:
        subject: The value stored in the ``sub`` claim.
        expires_delta: Token lifetime. Defaults to ``access_token_expire_minutes``
            from settings when *None*.

    Returns:
        A signed JWT string.
    """
    settings = get_settings()
    if expires_delta is None:
        expires_delta = timedelta(minutes=settings.access_token_expire_minutes)

    expire = datetime.now(timezone.utc) + expires_delta
    payload: dict[str, Any] = {"sub": subject, "exp": expire}
    return jwt.encode(payload, settings.secret_key, algorithm=settings.algorithm)


def decode_access_token(token: str) -> dict[str, Any]:
    """Decode and validate a JWT access token.

    Args:
        token: The raw JWT string from the ``Authorization: Bearer`` header.

    Returns:
        The decoded payload as a dict.

    Raises:
        JWTError: If the token is invalid, expired, or tampered.
    """
    settings = get_settings()
    return jwt.decode(token, settings.secret_key, algorithms=[settings.algorithm])


def get_subject(token: str) -> str:
    """Extract the ``sub`` claim from a validated token.

    Args:
        token: A raw JWT string.

    Returns:
        The subject string from the token payload.

    Raises:
        JWTError: If decoding fails or ``sub`` is missing.
    """
    payload = decode_access_token(token)
    sub = payload.get("sub")
    if sub is None:
        raise JWTError("Token missing 'sub' claim")
    return str(sub)
