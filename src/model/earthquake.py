from fastapi_sqlalchemy import db
from sqlalchemy import Column, String
from sqlalchemy.orm import relationship

from .base import Base


class Contact(Base):
    __tablename__ = "contact"
    name = Column(String, nullable=False)
    email = Column(String, nullable=False)
    role = Column(String, nullable=False)
    customers = relationship("CustomerContact", back_populates="contact")
