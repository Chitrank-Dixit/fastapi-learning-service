"""Item schemas for CRUD operations."""

from datetime import datetime
from pydantic import BaseModel, Field


class ItemBase(BaseModel):
    """Base item schema with common fields."""

    title: str = Field(..., min_length=1, max_length=255)
    description: str | None = None


class ItemCreate(ItemBase):
    """Schema for creating a new item."""

    pass


class ItemUpdate(BaseModel):
    """Schema for updating an item."""

    title: str | None = Field(None, min_length=1, max_length=255)
    description: str | None = None


class Item(ItemBase):
    """Schema for item response."""

    id: int
    owner_id: int
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}
