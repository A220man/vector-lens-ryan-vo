"""Tests for embedding collection functionality."""
import pytest_asyncio
import uuid
from datetime import datetime
from httpx import AsyncClient, ASGITransport
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine
from sqlalchemy import StaticPool
from app.main import create_app
from app.models.base import Base
from app.schemas import EmbeddingCollectionResponse


TEST_DATABASE_URL = "sqlite+aiosqlite:///:memory:"


@pytest_asyncio.fixture
async def test_engine():
    engine = create_async_engine(
        TEST_DATABASE_URL,
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield engine
    await engine.dispose()


@pytest_asyncio.fixture
async def db_session(test_engine) -> AsyncSession:
    async_session = async_sessionmaker(test_engine, class_=AsyncSession, expire_on_commit=False)
    async with async_session() as session:
        yield session


def test_embedding_collection_vector_stats_property():
    """Test EmbeddingCollectionResponse.vector_stats property (sync test)."""
    collection = EmbeddingCollectionResponse(
        id=uuid.UUID("12345678-1234-5678-1234-567812345678"),
        name="test",
        description=None,
        vector_dimension=768,
        vector_count=5,
        file_path=None,
        format=None,
        created_at=datetime.now(),
        updated_at=datetime.now(),
    )
    stats = collection.vector_stats
    assert stats == {"total_vectors": 5, "dimension": 768}


def test_embedding_collection_create_schema():
    """Test EmbeddingCollectionCreate schema validation."""
    from app.schemas import EmbeddingCollectionCreate
    
    # Valid creation
    create_payload = EmbeddingCollectionCreate(
        name="test_collection",
        description="Test description",
        vector_dimension=384,
    )
    assert create_payload.name == "test_collection"
    assert create_payload.description == "Test description"
    assert create_payload.vector_dimension == 384
    
    # Minimal - just name
    minimal = EmbeddingCollectionCreate(name="minimal")
    assert minimal.name == "minimal"
    assert minimal.vector_dimension == 384  # default

def test_embedding_collection_model_vector_stats_property():
    """Test EmbeddingCollection model vector_stats property."""
    from app.models import EmbeddingCollection
    
    collection = EmbeddingCollection(
        name="test_model",
        description=None,
        vector_dimension=768,
        vector_count=5,
        user_id=uuid.uuid4(),
    )
    stats = collection.vector_stats
    assert stats == {"total_vectors": 5, "dimension": 768}
