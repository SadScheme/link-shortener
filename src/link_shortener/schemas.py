from datetime import datetime

from pydantic import BaseModel, HttpUrl


class LinkBase(BaseModel):
    target_url: HttpUrl


class LinkCreate(LinkBase):
    pass


class LinkRead(LinkBase):
    id: int
    code: str
    created_at: datetime

    class Config:
        orm_mode = True
