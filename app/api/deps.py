"""Shared FastAPI dependencies."""

from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from app.auth.jwt import get_subject, JWTError  # type: ignore[attr-defined]

_bearer = HTTPBearer()


async def current_user_id(
    credentials: HTTPAuthorizationCredentials = Depends(_bearer),
) -> str:
    """Extract and validate the caller's user ID from the Bearer token.

    Args:
        credentials: The parsed ``Authorization: Bearer <token>`` header.

    Returns:
        The ``sub`` claim from the verified JWT — used as the ``owner_id``
        for all data-access queries.

    Raises:
        HTTPException 401: If the token is missing, expired, or invalid.
    """
    try:
        return get_subject(credentials.credentials)
    except Exception:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token",
            headers={"WWW-Authenticate": "Bearer"},
        )
