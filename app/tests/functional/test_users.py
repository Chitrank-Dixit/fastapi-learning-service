"""Functional tests for user endpoints."""

import pytest
from httpx import AsyncClient
from app.models.user import User


@pytest.mark.functional
@pytest.mark.asyncio
async def test_get_users_as_superuser(
    client: AsyncClient,
    test_user: User,
    test_superuser: User,
    superuser_token: str
):
    """Test getting users list as superuser."""
    response = await client.get(
        "/api/v1/users/",
        headers={"Authorization": f"Bearer {superuser_token}"},
    )
    
    assert response.status_code == 200
    data = response.json()
    assert len(data) >= 2  # At least test_user and test_superuser


@pytest.mark.functional
@pytest.mark.asyncio
async def test_get_users_as_regular_user(
    client: AsyncClient,
    test_user: User,
    user_token: str
):
    """Test getting users list as regular user (should fail)."""
    response = await client.get(
        "/api/v1/users/",
        headers={"Authorization": f"Bearer {user_token}"},
    )
    
    assert response.status_code == 403


@pytest.mark.functional
@pytest.mark.asyncio
async def test_get_own_user(
    client: AsyncClient,
    test_user: User,
    user_token: str
):
    """Test getting own user information."""
    response = await client.get(
        f"/api/v1/users/{test_user.id}",
        headers={"Authorization": f"Bearer {user_token}"},
    )
    
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == test_user.id
    assert data["email"] == test_user.email


@pytest.mark.functional
@pytest.mark.asyncio
async def test_get_other_user_as_regular_user(
    client: AsyncClient,
    test_user: User,
    test_superuser: User,
    user_token: str
):
    """Test getting other user's information as regular user (should fail)."""
    response = await client.get(
        f"/api/v1/users/{test_superuser.id}",
        headers={"Authorization": f"Bearer {user_token}"},
    )
    
    assert response.status_code == 403


@pytest.mark.functional
@pytest.mark.asyncio
async def test_update_own_user(
    client: AsyncClient,
    test_user: User,
    user_token: str
):
    """Test updating own user information."""
    response = await client.put(
        f"/api/v1/users/{test_user.id}",
        headers={"Authorization": f"Bearer {user_token}"},
        json={"full_name": "Updated Name"},
    )
    
    assert response.status_code == 200
    data = response.json()
    assert data["full_name"] == "Updated Name"


@pytest.mark.functional
@pytest.mark.asyncio
async def test_delete_user_as_superuser(
    client: AsyncClient,
    test_user: User,
    superuser_token: str
):
    """Test deleting user as superuser."""
    response = await client.delete(
        f"/api/v1/users/{test_user.id}",
        headers={"Authorization": f"Bearer {superuser_token}"},
    )
    
    assert response.status_code == 204
