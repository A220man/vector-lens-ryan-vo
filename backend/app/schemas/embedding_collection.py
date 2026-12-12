from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field
from uuid import UUID


class EmbeddingCollectionCreate(BaseModel):
    name: str = Field(..., min_length=1, description="Collection name")
    description: Optional[str] = Field(None, max_length=500, description="Optional description")
    vector_dimension: int = Field(384, ge=1, description="Vector dimension size")
    file_format: Optional[str] = Field(None, max_length=50, description="File format (npy, nparquet, json)")


class EmbeddingCollectionUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1, description="Collection name")
    description: Optional[str] = Field(None, max_length=500, description="Optional description")
    vector_dimension: Optional[int] = Field(None, ge=1, description="Vector dimension size")
    format: Optional[str] = Field(None, max_length=50, description="File format (npy, nparquet, json)")


class EmbeddingCollectionResponse(BaseModel):
    id: UUID
    name: str
    description: Optional[str] = None
    vector_dimension: int
    vector_count: int = 0
    file_path: Optional[str] = None
    format: Optional[str] = None
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}

    @property
    def vector_stats(self) -> dict:
        return {
            "total_vectors": self.vector_count,
            "dimension": self.vector_dimension,
        }
