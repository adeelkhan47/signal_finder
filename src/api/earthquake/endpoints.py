
from fastapi import APIRouter, HTTPException, Depends
from fastapi import Request


from api.earthquake.schemas import GetAllEarthQuake, CreateEarthQuake

from fastapi import status

from helpers.scraper import fetch_earthquakes, extract_earthquakes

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
    return {"earth_quakes": data,"count":len(data)}


