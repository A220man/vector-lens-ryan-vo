from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from typing import List
from uuid import UUID
import json

from app.core.config import get_settings
from app.core.database import get_db
from app.models import EmbeddingCollection
from app.schemas import EmbeddingCollectionCreate, EmbeddingCollectionResponse

router = APIRouter(prefix="/api/embeddings", tags=["embeddings"])
settings = get_settings()


@router.post(
    "/collections",
    response_model=EmbeddingCollectionResponse,
    status_code=201,
)
async def create_embedding_collection(
    payload: EmbeddingCollectionCreate,
    db: AsyncSession = Depends(get_db),
) -> EmbeddingCollectionResponse:
    """Create a new embedding collection."""
    collection = EmbeddingCollection(
        name=payload.name,
        description=payload.description,
        vector_dimension=payload.vector_dimension,
        user_id=UUID("00000000-0000-0000-0000-000000000001"),
    )
    db.add(collection)
    await db.commit()
    await db.refresh(collection)
    return EmbeddingCollectionResponse.model_validate(collection)


@router.get(
    "/collections",
)
async def list_embedding_collections(
    db: AsyncSession = Depends(get_db),
) -> list[EmbeddingCollectionResponse]:
    """List embedding collections."""
    result = await db.execute(select(EmbeddingCollection))
    collections = result.scalars().all()
    return [
        EmbeddingCollectionResponse.model_validate(c)
        for c in collections
    ]
