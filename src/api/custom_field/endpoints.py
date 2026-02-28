from fastapi import APIRouter, HTTPException, Depends, Request, status

from api.custom_field.schemas import GetCustomField,BaseCustomField
from model.custom_feild import CustomField

router = APIRouter()


@router.get("/get/{code}", response_model=GetCustomField)
def get_custom_field(
        request: Request,
        code: str = "",
):
    if code:
        custom_field = CustomField.get_by_code(code)
        if not custom_field:
            custom_field = CustomField(code=code)
            custom_field.insert()

        return custom_field
    else:
        raise HTTPException(status_code=400, detail="Code is empty.")



@router.post(
    "/edit/{id}",

    status_code=status.HTTP_201_CREATED,
    response_model=GetCustomField
)
def edit_custom_field(
        payload: BaseCustomField,
        id: int,
        request: Request):
    # Optional duplicate check
    custom_field = CustomField.get_by_id(id)
    if not custom_field:
        raise HTTPException(status_code=404, detail="custom_field not found.")

    update_data = {}
    if payload.custom_field_1 is not None:
        update_data["custom_field_1"] = payload.custom_field_1
    if payload.custom_field_2 is not None:
        update_data["custom_field_2"] = payload.custom_field_2
    if payload.custom_field_3 is not None:
        update_data["custom_field_3"] = payload.custom_field_3

    if update_data:
        custom_field.update(id, update_data)
    custom_field = CustomField.get_by_id(id)
    return custom_field



