from fastapi_sqlalchemy import db
from sqlalchemy import Column, String, Boolean

from .base import Base


class CustomField(Base):
    __tablename__ = "custom_feild"
    code = Column(String, default="")
    custom_field_1 = Column(String(1000), default="")
    custom_field_2 = Column(String(1000), default="")
    custom_field_3 = Column(String(1000), default="")


    @classmethod
    def get_by_code(cls, code: str):
        row = db.session.query(cls).filter_by(code=code).first()
        return row
