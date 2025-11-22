"""Functional tests for item endpoints."""

import pytest
from httpx import AsyncClient
from app.models.user import User
from app.models.item import Item as ItemModel
from sqlalchemy.ext.asyncio import AsyncSession


@pytest.mark.functional
@pytest.mark.asyncio
async def test_create_item(
    client: AsyncClient,
    test_user: User,
    user_token: str
):
    """Test creating an item."""
    response = await client.post(
        "/api/v1/items/",
        headers={"Authorization": f"Bearer {user_token}"},
        json={
            "title": "Test Item",
            "description": "Test Description",
        },
    )
    
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Test Item"
    assert data["description"] == "Test Description"
    assert data["owner_id"] == test_user.id


@pytest.mark.functional
@pytest.mark.asyncio
async def test_create_item_unauthorized(client: AsyncClient):
    """Test creating item without authentication."""
    response = await client.post(
        "/api/v1/items/",
        json={
            "title": "Test Item",
            "description": "Test Description",
        },
    )
    
    assert response.status_code == 401


@pytest.mark.functional
@pytest.mark.asyncio
async def test_get_items(
    client: AsyncClient,
    db_session: AsyncSession,
    test_user: User
):
    """Test getting items list."""
    # Create test items
    item1 = ItemModel(title="Item 1", description="Desc 1", owner_id=test_user.id)
    item2 = ItemModel(title="Item 2", description="Desc 2", owner_id=test_user.id)
    db_session.add_all([item1, item2])
    await db_session.commit()
    
    response = await client.get("/api/v1/items/")
    
    assert response.status_code == 200
    data = response.json()
    assert len(data) >= 2


@pytest.mark.functional
@pytest.mark.asyncio
async def test_get_item_by_id(
    client: AsyncClient,
    db_session: AsyncSession,
    test_user: User
):
    """Test getting item by ID."""
    item = ItemModel(title="Test Item", description="Test Desc", owner_id=test_user.id)
    db_session.add(item)
    await db_session.commit()
    await db_session.refresh(item)
    
    response = await client.get(f"/api/v1/items/{item.id}")
    
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == item.id
    assert data["title"] == "Test Item"


@pytest.mark.functional
@pytest.mark.asyncio
async def test_update_own_item(
    client: AsyncClient,
    db_session: AsyncSession,
    test_user: User,
    user_token: str
):
    """Test updating own item."""
    item = ItemModel(title="Original Title", description="Original Desc", owner_id=test_user.id)
    db_session.add(item)
    await db_session.commit()
    await db_session.refresh(item)
    
    response = await client.put(
        f"/api/v1/items/{item.id}",
        headers={"Authorization": f"Bearer {user_token}"},
        json={"title": "Updated Title"},
    )
    
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Updated Title"


@pytest.mark.functional
@pytest.mark.asyncio
async def test_update_other_users_item(
    client: AsyncClient,
    db_session: AsyncSession,
    test_user: User,
    test_superuser: User,
    user_token: str
):
    """Test updating item owned by another user (should fail)."""
    item = ItemModel(title="Item", description="Desc", owner_id=test_superuser.id)
    db_session.add(item)
    await db_session.commit()
    await db_session.refresh(item)
    
    response = await client.put(
        f"/api/v1/items/{item.id}",
        headers={"Authorization": f"Bearer {user_token}"},
        json={"title": "Hacked Title"},
    )
    
    assert response.status_code == 403


@pytest.mark.functional
@pytest.mark.asyncio
async def test_delete_own_item(
    client: AsyncClient,
    db_session: AsyncSession,
    test_user: User,
    user_token: str
):
    """Test deleting own item."""
    item = ItemModel(title="Item to Delete", description="Desc", owner_id=test_user.id)
    db_session.add(item)
    await db_session.commit()
    await db_session.refresh(item)
    
    response = await client.delete(
        f"/api/v1/items/{item.id}",
        headers={"Authorization": f"Bearer {user_token}"},
    )
    
    assert response.status_code == 204


@pytest.mark.functional
@pytest.mark.asyncio
async def test_delete_other_users_item(
    client: AsyncClient,
    db_session: AsyncSession,
    test_user: User,
    test_superuser: User,
    user_token: str
):
    """Test deleting item owned by another user (should fail)."""
    item = ItemModel(title="Item", description="Desc", owner_id=test_superuser.id)
    db_session.add(item)
    await db_session.commit()
    await db_session.refresh(item)
    
    response = await client.delete(
        f"/api/v1/items/{item.id}",
        headers={"Authorization": f"Bearer {user_token}"},
    )
    
    assert response.status_code == 403