from typing import List, Optional

from pydantic import BaseModel, model_validator
from typing import Optional, Literal


class EarthQuake(BaseModel):
    name: str

    class Config:
        orm_mode = True

class CreateEarthQuake(BaseModel):
    starttime: str
    endtime: str
    minmagnitude: float
    maxmagnitude: float
    region: Literal["world", "region"]
    minlatitude: Optional[float] = None
    maxlatitude: Optional[float] = None
    minlongitude: Optional[float] = None
    maxlongitude: Optional[float] = None

    @model_validator(mode="after")
    def validate_region_coordinates(cls, model):
        if model.region == "custom":
            missing = []
            for field in ["minlatitude", "maxlatitude", "minlongitude", "maxlongitude"]:
                if getattr(model, field) is None:
                    missing.append(field)
            if missing:
                raise ValueError(
                    f"For custom region, these fields are required: {', '.join(missing)}"
                )
        return model

    class Config:
        from_attributes = True

class GetEarthQuake(EarthQuake):
    id: int
    status: bool

    class Config:
        orm_mode = True


class EarthQuake(BaseModel):
    id: Optional[str] = None
    mag: Optional[str] = None
    place: Optional[str] = None
    time: Optional[str] = None
    updated: Optional[str] = None
    tz: Optional[str] = None
    url: Optional[str] = None
    detail: Optional[str] = None
    felt: Optional[str] = None
    cdi: Optional[str] = None
    mmi: Optional[str] = None
    alert: Optional[str] = None
    status: Optional[str] = None
    tsunami: Optional[str] = None
    sig: Optional[str] = None
    net: Optional[str] = None
    code: Optional[str] = None
    ids: Optional[str] = None
    sources: Optional[str] = None
    types: Optional[str] = None
    nst: Optional[str] = None
    dmin: Optional[str] = None
    rms: Optional[str] = None
    gap: Optional[str] = None
    magType: Optional[str] = None
    type: Optional[str] = None
    title: Optional[str] = None
    longitude: Optional[str] = None
    latitude: Optional[str] = None
    depth: Optional[str] = None


class GetAllEarthQuake(BaseModel):
    earth_quakes: List[EarthQuake]
    count: int

    class Config:
        orm_mode = True
