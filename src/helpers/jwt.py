from datetime import datetime, timedelta
from typing import Tuple, Union

from jose import jwt

from config import settings
from helpers.hash import create_hash, create_hmac_hash


def create_access_token(id: int, tenant_uuid: str = None) -> Tuple[str, str]:
    salt = datetime.utcnow().isoformat()  # acts like a timestamp
    message = f"{id}-{salt}"
    token_hash = create_hmac_hash(f"REFRESH_TOKEN::{message}")
    refresh_token = f"{id}..{salt}..{token_hash}"
    if tenant_uuid:
        access_token = jwt.encode(
            {"id": id,
             "tenant_uuid": tenant_uuid,
             "exp": datetime.utcnow()+timedelta(seconds=settings.jwt_expiry)},
            settings.jwt_private_key,
            algorithm="RS256",
        )
    else:
        access_token = jwt.encode(
            {"id": id,
             "exp": datetime.utcnow()+timedelta(seconds=settings.jwt_expiry)},
            settings.jwt_private_key,
            algorithm="RS256",
        )
    return access_token, refresh_token



def get_expiry_time():
    return int(datetime.utcnow().timestamp())+(settings.jwt_expiry * 60)


def decode_token(token: str) -> Tuple[Union[int, None], str]:
    """
    Decode JWT token

    Args:
        token: JWT Token

    Returns:
        User id, Error message 
        (User id is None in case of an error)
    """
    try:
        payload = jwt.decode(token, settings.jwt_public_key,
                             algorithms=["RS256"])
        if payload["id"]:
            return payload["id"], ""
    except jwt.ExpiredSignatureError:
        return None, "Expired token"
    except jwt.JWTError:
        return None, "Invalid token"
    except Exception as e:
        return None, str(e)
