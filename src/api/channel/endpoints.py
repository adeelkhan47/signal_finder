from fastapi import APIRouter, HTTPException, Depends, Request, status

from api.channel.schemas import GetChannel, GetAllChannels, CreateChannel,EditChannel
from model.channel import Channel

router = APIRouter()


@router.get("/get/{id}", response_model=GetChannel)
def get_channel(
        request: Request,
        id: int,
):
    channel = Channel.get_by_id(id)
    if not channel:
        raise HTTPException(status_code=404, detail="Channel not found")

    return channel


@router.get("/get_all", response_model=GetAllChannels)
def get_channels(
        request: Request,
):
    channels, count = Channel.filter_and_order({"start": 1,
         "limit": 20})
    return {"channels": channels, "count": count}


@router.post(
    "/create",
    status_code=status.HTTP_201_CREATED,
    response_model=GetChannel
)
def create_channel(
        payload: CreateChannel,
        request: Request):
    # Optional duplicate check
    record = Channel.get_by_name(payload.name)
    if record:
        raise HTTPException(status_code=409, detail="Channel already exists.")

    channel = Channel(
        order=payload.order,
        name=payload.name,
        nick_name=payload.nick_name,
        folder=payload.folder,
        latitude=payload.latitude,
        longitude=payload.longitude,
        status=True
    )

    channel.insert()
    return channel


@router.delete("/{id}")
def delete_channel(
        request: Request,
        id: int,
):
    channel = Channel.get_by_id(id)

    if not channel:
        raise HTTPException(status_code=404, detail="Channel not found")

    channel.delete()
    return {"status": "OK", "error": None}


@router.post("/edit", status_code=status.HTTP_201_CREATED,
             response_model=GetChannel)
def edit_channel(
        payload: EditChannel,
        request: Request,

):
    channel = Channel.get_by_id(payload.id)
    if not channel:
        raise HTTPException(status_code=404, detail="Channel not found.")
    update_data = {}
    if payload.name is not None:
        update_data["name"] = payload.name
    if payload.nick_name is not None:
        update_data["nick_name"] = payload.nick_name
    if payload.latitude is not None:
        update_data["latitude"] = payload.latitude
    if payload.longitude is not None:
        update_data["longitude"] = payload.longitude
    if payload.status is not None:
        update_data["status"] = payload.status
    if update_data:
        channel.update(payload.id, update_data)
    return channel