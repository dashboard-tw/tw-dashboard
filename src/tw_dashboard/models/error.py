"""Error models"""

from __future__ import annotations

from dataclasses import dataclass

from ..model import DataObject
from ..utils import MISSING, _Missing


@dataclass(kw_only=True)
class Error(DataObject):
    __schema_name__ = 'Error'
    error: ErrorError


@dataclass(kw_only=True)
class ErrorError(DataObject):
    __schema_name__ = 'ErrorError'
    code: str
    message: str


@dataclass(kw_only=True)
class OAuthError(DataObject):
    __schema_name__ = 'OAuthError'
    error: str
    error_description: str | _Missing = MISSING


__all__ = ['Error', 'ErrorError', 'OAuthError']
