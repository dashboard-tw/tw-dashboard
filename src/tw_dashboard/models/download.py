"""Download models"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime

from ..model import DataObject
from ..utils import MISSING, _Missing
from .metadata import Field


@dataclass(kw_only=True)
class DownloadIndex(DataObject):
    __schema_name__ = 'DownloadIndex'
    dataset: str | _Missing = MISSING
    description: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    files: list[DownloadIndexFilesItem] | _Missing = MISSING
    license_: str | _Missing = MISSING
    source: str | _Missing = MISSING
    updated_at: datetime | _Missing = MISSING


@dataclass(kw_only=True)
class DownloadIndexFilesItem(DataObject):
    __schema_name__ = 'DownloadIndexFilesItem'
    bytes: int | _Missing = MISSING
    file: str | _Missing = MISSING
    generated_at: datetime | _Missing = MISSING
    month: str | _Missing = MISSING
    rows: int | _Missing = MISSING
    sha256: str | _Missing = MISSING


__all__ = ['DownloadIndex', 'DownloadIndexFilesItem']
