from pydantic import BaseModel
from typing import List, Optional


class BaseCustomField(BaseModel):

    custom_field_1: Optional[str] = ""
    custom_field_2: Optional[str] = ""
    custom_field_3: Optional[str] = ""



class GetCustomField(BaseCustomField):
    id: int
    code: str

    class Config:
        orm_mode = True

