from sqlalchemy import Column, DateTime, Integer, String, func

from .base import Base


class Link(Base):
    __tablename__ = "links"

    id = Column(Integer, primary_key=True, index=True)
    target_url = Column(String(length=2048), nullable=False)
    code = Column(String(length=32), unique=True, index=True, nullable=False)
    created_at = Column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )
