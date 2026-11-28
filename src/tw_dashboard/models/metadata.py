"""Metadata models"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime

from ..model import DataObject
from ..utils import MISSING, _Missing


@dataclass(kw_only=True)
class DatasetSummary(DataObject):
    agency: str | _Missing = MISSING
    description: str | _Missing = MISSING
    has_county: bool | _Missing = MISSING
    has_sites: bool | _Missing = MISSING
    id: str | _Missing = MISSING
    last_observed_at: datetime | None | _Missing = MISSING
    license_: str | _Missing = MISSING
    name: str | _Missing = MISSING
    source_url: str | _Missing = MISSING
    status: str | _Missing = MISSING
    update_freq_seconds: int | _Missing = MISSING


@dataclass(kw_only=True)
class Empty(DataObject):
    pass


@dataclass(kw_only=True)
class Field(DataObject):
    description: str | _Missing = MISSING
    name: str | _Missing = MISSING
    type: str | _Missing = MISSING
    unit: str | _Missing = MISSING


@dataclass(kw_only=True)
class HistoryMeta(DataObject):
    dataset: str | _Missing = MISSING
    last_observed_at: datetime | None | _Missing = MISSING
    source: Source | _Missing = MISSING
    status: str | _Missing = MISSING
    from_: datetime | _Missing = MISSING
    next_cursor: str | _Missing = MISSING
    to: datetime | _Missing = MISSING


@dataclass(kw_only=True)
class HistoryMeta1(DataObject):
    from_: datetime | _Missing = MISSING
    next_cursor: str | _Missing = MISSING
    to: datetime | _Missing = MISSING


@dataclass(kw_only=True)
class Source(DataObject):
    agency: str | _Missing = MISSING
    license_: str | _Missing = MISSING
    url: str | _Missing = MISSING


@dataclass(kw_only=True)
class TableMeta(DataObject):
    dataset: str | _Missing = MISSING
    last_observed_at: datetime | None | _Missing = MISSING
    source: Source | _Missing = MISSING
    status: str | _Missing = MISSING


__all__ = ['DatasetSummary', 'Empty', 'Field', 'HistoryMeta', 'HistoryMeta1', 'Source', 'TableMeta']
