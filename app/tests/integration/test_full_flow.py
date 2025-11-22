"""Integration tests for complete user flows."""

import pytest
from httpx import AsyncClient


@pytest.mark.integration
@pytest.mark.asyncio
async def test_complete_user_flow(client: AsyncClient):
    """Test complete user registration and item CRUD flow."""
    # 1. Register a new user
    register_response = await client.post(
        "/api/v1/auth/register",
        json={
            "email": "flowtest@example.com",
            "username": "flowtest",
            "password": "flowpassword123",
            "full_name": "Flow Test User",
        },
    )
    assert register_response.status_code == 201
    user_data = register_response.json()
    user_id = user_data["id"]
    
    # 2. Login with the new user
    login_response = await client.post(
        "/api/v1/auth/login",
        data={"username": "flowtest", "password": "flowpassword123"},
    )
    assert login_response.status_code == 200
    token_data = login_response.json()
    access_token = token_data["access_token"]
    headers = {"Authorization": f"Bearer {access_token}"}
    
    # 3. Get current user info
    me_response = await client.get("/api/v1/auth/me", headers=headers)
    assert me_response.status_code == 200
    me_data = me_response.json()
    assert me_data["email"] == "flowtest@example.com"
    
    # 4. Create an item
    create_item_response = await client.post(
        "/api/v1/items/",
        headers=headers,
        json={
            "title": "My First Item",
            "description": "This is my first item",
        },
    )
    assert create_item_response.status_code == 201
    item_data = create_item_response.json()
    item_id = item_data["id"]
    assert item_data["owner_id"] == user_id
    
    # 5. Get the created item
    get_item_response = await client.get(f"/api/v1/items/{item_id}")
    assert get_item_response.status_code == 200
    get_item_data = get_item_response.json()
    assert get_item_data["title"] == "My First Item"
    
    # 6. Update the item
    update_item_response = await client.put(
        f"/api/v1/items/{item_id}",
        headers=headers,
        json={"title": "Updated Item Title"},
    )
    assert update_item_response.status_code == 200
    updated_item_data = update_item_response.json()
    assert updated_item_data["title"] == "Updated Item Title"
    
    # 7. Get all items
    list_items_response = await client.get("/api/v1/items/")
    assert list_items_response.status_code == 200
    items_list = list_items_response.json()
    assert len(items_list) >= 1
    assert any(item["id"] == item_id for item in items_list)
    
    # 8. Delete the item
    delete_item_response = await client.delete(
        f"/api/v1/items/{item_id}",
        headers=headers,
    )
    assert delete_item_response.status_code == 204
    
    # 9. Verify item is deleted
    get_deleted_item_response = await client.get(f"/api/v1/items/{item_id}")
    assert get_deleted_item_response.status_code == 404
    
    # 10. Update user profile
    update_user_response = await client.put(
        f"/api/v1/users/{user_id}",
        headers=headers,
        json={"full_name": "Updated Flow Test User"},
    )
    assert update_user_response.status_code == 200
    updated_user_data = update_user_response.json()
    assert updated_user_data["full_name"] == "Updated Flow Test User"


@pytest.mark.integration
@pytest.mark.asyncio
async def test_authentication_and_authorization_flow(client: AsyncClient):
    """Test authentication and authorization boundaries."""
    # 1. Create two users
    user1_response = await client.post(
        "/api/v1/auth/register",
        json={
            "email": "user1@example.com",
            "username": "user1",
            "password": "password123",
        },
    )
    assert user1_response.status_code == 201
    user1_id = user1_response.json()["id"]
    
    user2_response = await client.post(
        "/api/v1/auth/register",
        json={
            "email": "user2@example.com",
            "username": "user2",
            "password": "password123",
        },
    )
    assert user2_response.status_code == 201
    
    # 2. Login as user1
    login1_response = await client.post(
        "/api/v1/auth/login",
        data={"username": "user1", "password": "password123"},
    )
    token1 = login1_response.json()["access_token"]
    headers1 = {"Authorization": f"Bearer {token1}"}
    
    # 3. Login as user2
    login2_response = await client.post(
        "/api/v1/auth/login",
        data={"username": "user2", "password": "password123"},
    )
    token2 = login2_response.json()["access_token"]
    headers2 = {"Authorization": f"Bearer {token2}"}
    
    # 4. User1 creates an item
    item_response = await client.post(
        "/api/v1/items/",
        headers=headers1,
        json={"title": "User1's Item", "description": "Private item"},
    )
    item_id = item_response.json()["id"]
    
    # 5. User2 tries to update User1's item (should fail)
    update_response = await client.put(
        f"/api/v1/items/{item_id}",
        headers=headers2,
        json={"title": "Hacked Title"},
    )
    assert update_response.status_code == 403
    
    # 6. User2 tries to delete User1's item (should fail)
    delete_response = await client.delete(
        f"/api/v1/items/{item_id}",
        headers=headers2,
    )
    assert delete_response.status_code == 403
    
    # 7. User1 can successfully update their own item
    update_own_response = await client.put(
        f"/api/v1/items/{item_id}",
        headers=headers1,
        json={"title": "Updated by Owner"},
    )
    assert update_own_response.status_code == 200
    
    # 8. User2 tries to view User1's profile (should fail)
    view_profile_response = await client.get(
        f"/api/v1/users/{user1_id}",
        headers=headers2,
    )
    assert view_profile_response.status_code == 403