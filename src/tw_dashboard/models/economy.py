"""Economy models"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date

from ..model import DataObject


@dataclass(kw_only=True)
class BuildingPermit(DataObject):
    __schema_name__ = 'BuildingPermit'
    area: str | None
    cases: float | None
    floor_area: float | None
    home_cases: float | None
    month: date | None


@dataclass(kw_only=True)
class EconIndicator(DataObject):
    __schema_name__ = 'EconIndicator'
    month: date | None
    series: str | None
    value: float | None


@dataclass(kw_only=True)
class ForeignResident(DataObject):
    __schema_name__ = 'ForeignResident'
    county_code: str | None
    nationality: str | None
    residents: int | None
    year: int | None


@dataclass(kw_only=True)
class IncomeTown(DataObject):
    __schema_name__ = 'IncomeTown'
    county_code: str | None
    households: int | None
    income_k: int | None
    mean_k: int | None
    median_k: int | None
    town: str | None
    year: int | None


@dataclass(kw_only=True)
class IndustryStat(DataObject):
    __schema_name__ = 'IndustryStat'
    industry: str | None
    month: date | None
    value: float | None


@dataclass(kw_only=True)
class MarketDaily(DataObject):
    __schema_name__ = 'MarketDaily'
    date: date | None
    series: str | None
    value: float | None


@dataclass(kw_only=True)
class OccInjury(DataObject):
    __schema_name__ = 'OccInjury'
    company: str | None
    county_code: str | None
    date: date | None
    disaster_type: str | None
    industry: str | None
    victims: int | None


@dataclass(kw_only=True)
class ParentalLeave(DataObject):
    __schema_name__ = 'ParentalLeave'
    female: float | None
    female_amount: float | None
    male: float | None
    male_amount: float | None
    month: date | None


@dataclass(kw_only=True)
class RealEstate(DataObject):
    __schema_name__ = 'RealEstate'
    area_m2: float | None
    building_type: str | None
    county_code: str | None
    deal_date: date | None
    district: str | None
    kind: str | None
    main_use: str | None
    rooms: int | None
    season: str | None
    serial: str | None
    special: bool | None
    target: str | None
    total_price: int | None
    unit_price: float | None


@dataclass(kw_only=True)
class TaxRevenue(DataObject):
    __schema_name__ = 'TaxRevenue'
    amount: float | None
    month: date | None
    tax: str | None


@dataclass(kw_only=True)
class Trade(DataObject):
    __schema_name__ = 'Trade'
    exports: float | None
    imports: float | None
    month: date | None


@dataclass(kw_only=True)
class UnempCounty(DataObject):
    __schema_name__ = 'UnempCounty'
    area: str | None
    period: str | None
    rate: float | None


@dataclass(kw_only=True)
class VisitorArrival(DataObject):
    __schema_name__ = 'VisitorArrival'
    country: str | None
    region: str | None
    visitors: float | None
    year: int | None


@dataclass(kw_only=True)
class WageMonth(DataObject):
    __schema_name__ = 'WageMonth'
    industry: str | None
    month: date | None
    wage: float | None


__all__ = ['BuildingPermit', 'EconIndicator', 'ForeignResident', 'IncomeTown', 'IndustryStat', 'MarketDaily', 'OccInjury', 'ParentalLeave', 'RealEstate', 'TaxRevenue', 'Trade', 'UnempCounty', 'VisitorArrival', 'WageMonth']
