import secrets

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from .models import Link
from ..schemas import LinkCreate


async def _generate_code(length: int = 8) -> str:
    return secrets.token_urlsafe(length)[:length]


async def create_link(session: AsyncSession, payload: LinkCreate) -> Link:
    code = await _generate_code()
    link = Link(target_url=payload.target_url, code=code)
    session.add(link)
    await session.commit()
    await session.refresh(link)
    return link


async def get_link_by_code(session: AsyncSession, code: str) -> Link | None:
    result = await session.execute(select(Link).where(Link.code == code))
    return result.scalar_one_or_none()
