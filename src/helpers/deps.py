from fastapi import Request
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from common.enums import UserRole
from config import settings
from helpers.jwt import decode_token
from helpers.response import error
from model import Role
from model.user import User

class SuperAdminAuth(HTTPBearer):
    def __init__(self, auto_error: bool = True):
        super(SuperAdminAuth, self).__init__(auto_error=auto_error)

    async def __call__(self, request: Request):
        credentials: HTTPAuthorizationCredentials = await super(SuperAdminAuth,
                                                                self).__call__(
            request
        )
        if credentials:
            if not credentials.scheme == "Bearer":
                raise error("Invalid authentication scheme.", code=401)
            user_id, uuid = decode_token(credentials.credentials)
            if user_id is None:
                raise error("Invalid authentication", code=401)
            if uuid:
                user = User.get_by_id(user_id,uuid)
            else:
                user = User.get_by_id(user_id)
            if not user:
                raise error("User not found", code=401)
            if user.role.name == UserRole.SuperAdmin.value:
                return user
            else:
                raise error("No permission.", code=401)
        raise error("Invalid authorization code.", code=401)

class AdminAuth(HTTPBearer):
    def __init__(self, auto_error: bool = True):
        super(AdminAuth, self).__init__(auto_error=auto_error)

    async def __call__(self, request: Request):
        credentials: HTTPAuthorizationCredentials = await super(AdminAuth,
                                                                self).__call__(
            request
        )
        if credentials:
            if not credentials.scheme == "Bearer":
                raise error("Invalid authentication scheme.", code=401)
            user_id, uuid = decode_token(credentials.credentials)
            if user_id is None:
                raise error("Invalid authentication", code=401)
            user = User.get_by_id(user_id)
            if not user:
                raise error("User not found", code=401)
            if (user.role.name == UserRole.Admin.value or user.role.name ==
                    UserRole.SuperAdmin.name):
                return user
            else:
                raise error("No permission.", code=401)
        raise error("Invalid authorization code.", code=401)


class EmployeeAuth(HTTPBearer):
    def __init__(self, auto_error: bool = True):
        super(EmployeeAuth, self).__init__(auto_error=auto_error)

    async def __call__(self, request: Request):
        credentials: HTTPAuthorizationCredentials = await super(EmployeeAuth,
                                                                self).__call__(
            request
        )
        if credentials:
            if not credentials.scheme == "Bearer":
                raise error("Invalid authentication scheme.", code=401)
            user_id, uuid = decode_token(credentials.credentials)
            if user_id is None:
                raise error("Invalid authentication", code=401)
            user = User.get_by_id(user_id)
            if not user:
                raise error("User not found", code=401)
            if (user.role.name == UserRole.Admin.value or user.role.name ==
                    UserRole.Employee.value or user.role.name ==
                    UserRole.SuperAdmin.name):
                return user
            else:
                raise error("No permission.", code=401)
        raise error("Invalid authorization code.", code=401)
