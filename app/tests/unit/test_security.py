"""Unit tests for security module."""

import pytest
from app.core.security import (
    create_access_token,
    decode_token,
    get_password_hash,
    verify_password,
)


@pytest.mark.unit
def test_password_hashing():
    """Test password hashing and verification."""
    password = "testpassword123"
    hashed = get_password_hash(password)
    
    assert hashed != password
    assert verify_password(password, hashed)
    assert not verify_password("wrongpassword", hashed)


@pytest.mark.unit
def test_create_and_decode_token():
    """Test JWT token creation and decoding."""
    user_id = 123
    token = create_access_token(subject=user_id)
    
    assert token is not None
    assert isinstance(token, str)
    
    payload = decode_token(token)
    assert payload is not None
    assert payload["sub"] == str(user_id)


@pytest.mark.unit
def test_decode_invalid_token():
    """Test decoding invalid token."""
    invalid_token = "invalid.token.here"
    payload = decode_token(invalid_token)
    
    assert payload is None
