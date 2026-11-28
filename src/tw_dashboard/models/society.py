"""Society models"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date

from ..model import DataObject


@dataclass(kw_only=True)
class CrimeMonth(DataObject):
    cases: int | None
    category: str | None
    county_code: str | None
    month: date | None


@dataclass(kw_only=True)
class Election(DataObject):
    area: str | None
    cand_no: str | None
    elected: bool | None
    election_id: str | None
    name: str | None
    party: str | None
    pct: float | None
    votes: float | None


@dataclass(kw_only=True)
class ElectionLive(DataObject):
    cand_no: int | None
    county_code: str | None
    elected: bool | None
    name: str | None
    party: str | None
    pct: float | None
    votes: float | None


@dataclass(kw_only=True)
class LowIncome(DataObject):
    li_households: float | None
    li_persons: float | None
    mli_households: float | None
    mli_persons: float | None
    year: int | None


@dataclass(kw_only=True)
class PopulationYear(DataObject):
    county_code: str | None
    female: int | None
    households: int | None
    male: int | None
    population: int | None
    year: int | None


@dataclass(kw_only=True)
class ProtectionCase(DataObject):
    cases: int | None
    county_code: str | None
    gender: str | None
    kind: str | None
    relation: str | None
    year: int | None


@dataclass(kw_only=True)
class Referendum(DataObject):
    agree: float | None
    agree_pct: float | None
    case_no: int | None
    disagree: float | None
    electorate: float | None
    passed: bool | None
    title: str | None
    turnout_pct: float | None
    year: int | None


@dataclass(kw_only=True)
class VitalMonth(DataObject):
    births: int | None
    county_code: str | None
    deaths: int | None
    divorces: int | None
    marriages: int | None
    month: date | None


@dataclass(kw_only=True)
class WelfareFacility(DataObject):
    address: str | None
    category: str | None
    code: str | None
    county_code: str | None
    lat: float | None
    lng: float | None
    name: str | None
    subcategory: str | None


__all__ = ['CrimeMonth', 'Election', 'ElectionLive', 'LowIncome', 'PopulationYear', 'ProtectionCase', 'Referendum', 'VitalMonth', 'WelfareFacility']
