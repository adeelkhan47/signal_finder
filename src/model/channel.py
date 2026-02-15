from fastapi_sqlalchemy import db
from sqlalchemy import Column, String, Boolean

from .base import Base


class Channel(Base):
    __tablename__ = "channel"
    order = Column(String, default="")
    name = Column(String, nullable=False)
    nick_name = Column(String, nullable=False)
    folder = Column(String, default="")
    latitude = Column(String, nullable=False)
    longitude = Column(String, nullable=False)
    status = Column(Boolean, default=True)

    @classmethod
    def get_by_name(cls, name: str):
        row = db.session.query(cls).filter_by(name=name).first()
        return row
