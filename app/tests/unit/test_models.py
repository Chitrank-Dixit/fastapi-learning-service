"""Unit tests for database models."""

import pytest
from app.models.user import User
from app.models.item import Item


@pytest.mark.unit
def test_user_model_creation():
    """Test User model instantiation."""
    user = User(
        email="test@example.com",
        username="testuser",
        full_name="Test User",
        hashed_password="hashedpassword",
    )
    
    assert user.email == "test@example.com"
    assert user.username == "testuser"
    assert user.full_name == "Test User"
    assert user.is_active is True
    assert user.is_superuser is False


@pytest.mark.unit
def test_item_model_creation():
    """Test Item model instantiation."""
    item = Item(
        title="Test Item",
        description="Test Description",
        owner_id=1,
    )
    
    assert item.title == "Test Item"
    assert item.description == "Test Description"
    assert item.owner_id == 1
