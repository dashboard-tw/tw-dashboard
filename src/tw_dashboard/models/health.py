"""Health models"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date

from ..model import DataObject


@dataclass(kw_only=True)
class Aed(DataObject):
    __schema_name__ = 'Aed'
    address: str | None
    aed_id: str | None
    category: str | None
    county_code: str | None
    lat: float | None
    lng: float | None
    place: str | None
    spot: str | None
    town: str | None


@dataclass(kw_only=True)
class CancerIncidence(DataObject):
    __schema_name__ = 'CancerIncidence'
    area: str | None
    asr: float | None
    cancer: str | None
    cases: float | None
    sex: str | None
    year: int | None


@dataclass(kw_only=True)
class DeathCause(DataObject):
    __schema_name__ = 'DeathCause'
    cause: str | None
    county_code: str | None
    deaths: float | None
    year: int | None


@dataclass(kw_only=True)
class DengueDaily(DataObject):
    __schema_name__ = 'DengueDaily'
    cases: int | None
    county_code: str | None
    imported: bool | None
    onset_date: date | None
    town: str | None


@dataclass(kw_only=True)
class DrugClaim(DataObject):
    __schema_name__ = 'DrugClaim'
    months: int | None
    name: str | None
    qty: float | None
    year: int | None


@dataclass(kw_only=True)
class ErCrowding(DataObject):
    __schema_name__ = 'ErCrowding'
    county_code: str | None
    hosp_id: str | None
    hosp_name: str | None
    national_pct: float | None
    quarter: str | None
    ratio_pct: float | None


@dataclass(kw_only=True)
class HomeCare(DataObject):
    __schema_name__ = 'HomeCare'
    county_code: str | None
    hosp_id: str | None
    hosp_name: str | None
    lead: bool | None
    team_code: str | None
    team_name: str | None


@dataclass(kw_only=True)
class ImagingDevice(DataObject):
    __schema_name__ = 'ImagingDevice'
    age_years: int | None
    brand: str | None
    county_code: str | None
    hosp_id: str | None
    hosp_name: str | None
    kind: str | None
    model: str | None
    spec: float | None


@dataclass(kw_only=True)
class LtcFacility(DataObject):
    __schema_name__ = 'LtcFacility'
    abc: str | None
    address: str | None
    beds: int | None
    contract_end: date | None
    county_code: str | None
    facility_id: str | None
    lat: float | None
    lon: float | None
    name: str | None
    residents: int | None
    services: str | None
    town_code: str | None


@dataclass(kw_only=True)
class MedicalFacility(DataObject):
    __schema_name__ = 'MedicalFacility'
    address: str | None
    contract_end: date | None
    county_code: str | None
    departments: str | None
    facility_id: str | None
    kind: str | None
    level: str | None
    name: str | None
    phone: str | None
    services: str | None


@dataclass(kw_only=True)
class NhiIndicator(DataObject):
    __schema_name__ = 'NhiIndicator'
    county_code: str | None
    hosp_id: str | None
    hosp_name: str | None
    indicator: str | None
    quarter: str | None
    value_pct: float | None


@dataclass(kw_only=True)
class NhiVisit(DataObject):
    __schema_name__ = 'NhiVisit'
    county_code: str | None
    disease: str | None
    total: int | None
    visit_type: str | None
    visits: int | None
    week: int | None
    week_start: date | None
    year: int | None


@dataclass(kw_only=True)
class SelfPayItem(DataObject):
    __schema_name__ = 'SelfPayItem'
    category: str | None
    county_code: str | None
    func_class: str | None
    hosp_id: str | None
    hosp_name: str | None
    item_code: str | None
    name: str | None
    nhi_points: float | None
    price: float | None


__all__ = ['Aed', 'CancerIncidence', 'DeathCause', 'DengueDaily', 'DrugClaim', 'ErCrowding', 'HomeCare', 'ImagingDevice', 'LtcFacility', 'MedicalFacility', 'NhiIndicator', 'NhiVisit', 'SelfPayItem']
