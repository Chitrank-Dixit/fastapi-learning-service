"""Item CRUD endpoints."""

from typing import Annotated
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.api.deps import get_current_active_user
from app.database import get_db
from app.models.item import Item as ItemModel
from app.models.user import User as UserModel
from app.schemas.item import Item, ItemCreate, ItemUpdate

router = APIRouter()


@router.post("/", response_model=Item, status_code=status.HTTP_201_CREATED)
async def create_item(
    item_in: ItemCreate,
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[UserModel, Depends(get_current_active_user)],
) -> ItemModel:
    """
    Create new item.
    
    Args:
        item_in: Item creation data
        db: Database session
        current_user: Current active user
        
    Returns:
        Created item object
    """
    db_item = ItemModel(
        **item_in.model_dump(),
        owner_id=current_user.id
    )
    db.add(db_item)
    await db.commit()
    await db.refresh(db_item)
    
    return db_item


@router.get("/", response_model=list[Item])
async def read_items(
    db: Annotated[AsyncSession, Depends(get_db)],
    skip: int = 0,
    limit: int = 100,
) -> list[ItemModel]:
    """
    Retrieve items (public endpoint).
    
    Args:
        db: Database session
        skip: Number of records to skip
        limit: Maximum number of records to return
        
    Returns:
        List of items
    """
    result = await db.execute(select(ItemModel).offset(skip).limit(limit))
    items = result.scalars().all()
    return list(items)


@router.get("/{item_id}", response_model=Item)
async def read_item(
    item_id: int,
    db: Annotated[AsyncSession, Depends(get_db)],
) -> ItemModel:
    """
    Get item by ID.
    
    Args:
        item_id: Item ID
        db: Database session
        
    Returns:
        Item object
        
    Raises:
        HTTPException: If item not found
    """
    result = await db.execute(select(ItemModel).where(ItemModel.id == item_id))
    item = result.scalar_one_or_none()
    
    if not item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Item not found"
        )
    
    return item


@router.put("/{item_id}", response_model=Item)
async def update_item(
    item_id: int,
    item_in: ItemUpdate,
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[UserModel, Depends(get_current_active_user)],
) -> ItemModel:
    """
    Update item.
    
    Args:
        item_id: Item ID
        item_in: Item update data
        db: Database session
        current_user: Current active user
        
    Returns:
        Updated item object
        
    Raises:
        HTTPException: If item not found or no permission
    """
    result = await db.execute(select(ItemModel).where(ItemModel.id == item_id))
    item = result.scalar_one_or_none()
    
    if not item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Item not found"
        )
    
    # Only owner or superuser can update
    if item.owner_id != current_user.id and not current_user.is_superuser:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not enough permissions"
        )
    
    # Update fields
    update_data = item_in.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(item, field, value)
    
    await db.commit()
    await db.refresh(item)
    
    return item


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_item(
    item_id: int,
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[UserModel, Depends(get_current_active_user)],
) -> None:
    """
    Delete item.
    
    Args:
        item_id: Item ID
        db: Database session
        current_user: Current active user
        
    Raises:
        HTTPException: If item not found or no permission
    """
    result = await db.execute(select(ItemModel).where(ItemModel.id == item_id))
    item = result.scalar_one_or_none()
    
    if not item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Item not found"
        )
    
    # Only owner or superuser can delete
    if item.owner_id != current_user.id and not current_user.is_superuser:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not enough permissions"
        )
    
    await db.delete(item)
    await db.commit()