import uuid
from datetime import datetime
from sqlalchemy import String, DateTime, func, Float
from sqlalchemy.orm import Mapped, mapped_column
from app.models.base import Base, TimestampMixin


class EmbeddingCollection(Base, TimestampMixin):
    __tablename__ = "embedding_collections"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    description: Mapped[str | None] = mapped_column(String(500), nullable=True)
    user_id: Mapped[uuid.UUID] = mapped_column(nullable=False)
    vector_dimension: Mapped[int] = mapped_column(nullable=False, default=384)
    vector_count: Mapped[int] = mapped_column(default=0, nullable=False)
    file_path: Mapped[str | None] = mapped_column(String(500), nullable=True)
    format: Mapped[str | None] = mapped_column(String(50), nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False
    )

    def to_dict(self) -> dict:
        return {
            "id": str(self.id),
            "name": self.name,
            "description": self.description,
            "user_id": str(self.user_id),
            "vector_dimension": self.vector_dimension,
            "vector_count": self.vector_count,
            "file_path": self.file_path,
            "format": self.format,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
        }

    @property
    def vector_stats(self) -> dict:
        return {
            "total_vectors": self.vector_count,
            "dimension": self.vector_dimension,
        }
