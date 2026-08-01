from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.responses import RedirectResponse
from sqlalchemy.ext.asyncio import AsyncSession

from ...db import crud
from ...db.session import get_async_session
from ...schemas import LinkCreate, LinkRead

router = APIRouter()


@router.post("/links", response_model=LinkRead, status_code=status.HTTP_201_CREATED)
async def create_link(
    payload: LinkCreate, session: AsyncSession = Depends(get_async_session)
) -> LinkRead:
    link = await crud.create_link(session, payload)
    return link


@router.get("/links/{code}", response_model=LinkRead)
async def read_link(
    code: str, session: AsyncSession = Depends(get_async_session)
) -> LinkRead:
    link = await crud.get_link_by_code(session, code)
    if not link:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Link not found"
        )
    return link


@router.get("/{code}")
async def redirect_to_target(
    code: str, session: AsyncSession = Depends(get_async_session)
) -> RedirectResponse:
    link = await crud.get_link_by_code(session, code)
    if not link:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Link not found"
        )
    return RedirectResponse(url=link.target_url)
