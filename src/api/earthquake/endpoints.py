from fastapi import APIRouter, HTTPException, Depends
from fastapi import Request

from api.earthquake.schemas import GetAllEarthQuake, CreateEarthQuake

from fastapi import status

from helpers.common import calculate_distance_km
from helpers.scraper import fetch_earthquakes, extract_earthquakes
from model import Channel

router = APIRouter()


# @router.get("/get_all", response_model=GetAllRoles)
# def get_earthquakes(request: Request, current_user: User = Depends(AdminAuth())):
#     roles, count = Role.filter_and_order(
#         {"name:neq": f'{UserRole.SuperAdmin.value}'})
#     return {"roles": roles, "count": count}


@router.post("/create", status_code=status.HTTP_201_CREATED,
             response_model=GetAllEarthQuake)
def create_earthquake(payload: CreateEarthQuake, request: Request,
                      ):
    data = fetch_earthquakes(
        starttime=payload.starttime,
        endtime=payload.endtime,
        minlatitude=payload.minlatitude,
        maxlatitude=payload.maxlatitude,
        minlongitude=payload.minlongitude,
        maxlongitude=payload.maxlongitude,
        minmagnitude=payload.minmagnitude,
        maxmagnitude=payload.maxmagnitude,
    )
    data = extract_earthquakes(data)

    channels, count = Channel.filter_and_order({"start": 1,"limit": 100})

    for earthquake in data:
        earthquake["channel_distance"] = {}
        for channel in channels:
            channel_long = channel.longitude
            channel_lat = channel.latitude
            earthquake_lat = earthquake["latitude"]
            earthquake_long = earthquake["longitude"]
            distance = calculate_distance_km(float(channel_lat), float(channel_long), float(earthquake_lat),
                                             float(earthquake_long))
            earthquake["channel_distance"][channel.nick_name] = str(distance)+" KM"
    return {"earth_quakes": data, "count": len(data)}
