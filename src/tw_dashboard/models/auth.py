"""Auth models"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

from ..model import DataObject
from ..utils import MISSING, _Missing


@dataclass(kw_only=True)
class GetTokenBody(DataObject):
    __schema_name__ = 'GetTokenBody'
    client_id: str | _Missing = MISSING
    client_secret: str | _Missing = MISSING
    grant_type: Literal['client_credentials']


@dataclass(kw_only=True)
class Token(DataObject):
    __schema_name__ = 'Token'
    access_token: str
    expires_in: int
    token_type: Literal['Bearer']


__all__ = ['GetTokenBody', 'Token']
