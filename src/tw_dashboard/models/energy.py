"""Energy models"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date, datetime

from ..model import DataObject


@dataclass(kw_only=True)
class FuelPrice(DataObject):
    effective_at: datetime | None
    price: float | None
    product: str | None
    unit: str | None


@dataclass(kw_only=True)
class FuelStation(DataObject):
    address: str | None
    county_code: str | None
    freeway: bool | None
    has_98: bool | None
    has_diesel: bool | None
    kind: str | None
    lat: float | None
    lon: float | None
    name: str | None
    open_hours: str | None
    operating: bool | None
    self_service: bool | None
    station_id: str | None
    town: str | None


@dataclass(kw_only=True)
class PowerGen(DataObject):
    capacity_mw: float | None
    net_gen_mw: float | None
    observed_at: datetime | None
    remark: str | None
    unit_id: int | None


@dataclass(kw_only=True)
class PowerGenSite(DataObject):
    county_code: str | None
    fuel_type: str | None
    is_private: bool | None
    plant_name: str | None
    unit_id: int | None
    unit_name: str | None


@dataclass(kw_only=True)
class PowerLoad(DataObject):
    fore_indicator: str | None
    fore_peak_hours: str | None
    fore_peak_load_mw: float | None
    fore_reserve_mw: float | None
    fore_reserve_pct: float | None
    fore_supply_mw: float | None
    load_mw: float | None
    observed_at: datetime | None
    util_pct: float | None


@dataclass(kw_only=True)
class PowerOutage(DataObject):
    area: str | None
    county_code: str | None
    district: str | None
    expected_restore: str | None
    households: int | None
    info: str | None
    observed_at: datetime | None
    seq: int | None


@dataclass(kw_only=True)
class PowerPeakDaily(DataObject):
    date: date | None
    indicator: str | None
    peak_load_mw: float | None
    reserve_mw: float | None
    reserve_pct: float | None
    supply_mw: float | None


@dataclass(kw_only=True)
class PowerRegion(DataObject):
    gen_mw: float | None
    load_mw: float | None
    observed_at: datetime | None
    region: str | None


@dataclass(kw_only=True)
class PowerSales(DataObject):
    county_code: str | None
    kwh: int | None
    month: date | None
    sector: str | None


@dataclass(kw_only=True)
class PowerSupplyDaily(DataObject):
    date: date | None
    industrial_gwh: float | None
    net_peak_capacity_mw: float | None
    peak_load_mw: float | None
    reserve_mw: float | None
    reserve_pct: float | None
    residential_gwh: float | None


@dataclass(kw_only=True)
class PowerSupplyForecast(DataObject):
    forecast_date: date | None
    net_peak_capacity_mw: float | None
    peak_load_mw: float | None
    published_on: date | None
    reserve_mw: float | None
    reserve_pct: float | None


@dataclass(kw_only=True)
class RenewableMonth(DataObject):
    gen_mwh: float | None
    month: date | None
    source: str | None


__all__ = ['FuelPrice', 'FuelStation', 'PowerGen', 'PowerGenSite', 'PowerLoad', 'PowerOutage', 'PowerPeakDaily', 'PowerRegion', 'PowerSales', 'PowerSupplyDaily', 'PowerSupplyForecast', 'RenewableMonth']
