from pydantic import BaseModel
from typing import List, Optional


class BaseChannel(BaseModel):
    order: Optional[str] = ""
    name: str
    nick_name: str
    folder: Optional[str] = ""
    latitude: str
    longitude: str
    status: Optional[bool] = True


class CreateChannel(BaseChannel):
    pass


class GetChannel(BaseChannel):
    id: int

    class Config:
        orm_mode = True


class GetAllChannels(BaseModel):
    channels: List[GetChannel]
    count: int
