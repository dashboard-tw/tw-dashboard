"""Environment models"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date, datetime

from ..model import DataObject


@dataclass(kw_only=True)
class AqiForecast(DataObject):
    __schema_name__ = 'AqiForecast'
    aqi: int | None
    area: str | None
    content: str | None
    forecast_date: date | None
    major_pollutant: str | None
    minor_aqi: int | None
    minor_pollutant: str | None
    published_at: datetime | None


@dataclass(kw_only=True)
class AqiObs(DataObject):
    __schema_name__ = 'AqiObs'
    aqi: int | None
    co: float | None
    co_8hr: float | None
    no: float | None
    no2: float | None
    nox: float | None
    o3: float | None
    o3_8hr: float | None
    observed_at: datetime | None
    pm10: float | None
    pm10_avg: float | None
    pm25: float | None
    pm25_avg: float | None
    pollutant: str | None
    site_id: int | None
    so2: float | None
    so2_avg: float | None
    status: str | None
    wind_dir: float | None
    wind_speed: float | None


@dataclass(kw_only=True)
class AqiObsSite(DataObject):
    __schema_name__ = 'AqiObsSite'
    county_code: str | None
    lat: float | None
    lon: float | None
    name: str | None
    site_id: int | None


@dataclass(kw_only=True)
class ReservoirObs(DataObject):
    __schema_name__ = 'ReservoirObs'
    effective_storage: float | None
    inflow: float | None
    observed_at: datetime | None
    rainfall: float | None
    reservoir_id: str | None
    status_type: int | None
    storage_pct: float | None
    total_outflow: float | None
    water_level: float | None


@dataclass(kw_only=True)
class ReservoirObsSite(DataObject):
    __schema_name__ = 'ReservoirObsSite'
    county_code: str | None
    effective_capacity: float | None
    is_major: bool | None
    lat: float | None
    lon: float | None
    name: str | None
    reservoir_id: str | None


@dataclass(kw_only=True)
class RiverLevel(DataObject):
    __schema_name__ = 'RiverLevel'
    observed_at: datetime | None
    station_id: str | None
    water_level_m: float | None


@dataclass(kw_only=True)
class RiverLevelSite(DataObject):
    __schema_name__ = 'RiverLevelSite'
    alert1_m: float | None
    alert2_m: float | None
    alert3_m: float | None
    county_code: str | None
    is_active: bool | None
    lat: float | None
    lon: float | None
    name: str | None
    river_name: str | None
    station_id: str | None


@dataclass(kw_only=True)
class RiverQuality(DataObject):
    __schema_name__ = 'RiverQuality'
    rpi: float | None
    sampled_at: datetime | None
    site_id: str | None


@dataclass(kw_only=True)
class RiverQualitySite(DataObject):
    __schema_name__ = 'RiverQualitySite'
    basin: str | None
    county_code: str | None
    lat: float | None
    lon: float | None
    name: str | None
    river: str | None
    site_id: str | None
    township: str | None


@dataclass(kw_only=True)
class Waste(DataObject):
    __schema_name__ = 'Waste'
    county_code: str | None
    food_t: float | None
    garbage_t: float | None
    per_capita_kg: float | None
    period: date | None
    period_type: str | None
    recycled_t: float | None
    total_t: float | None


@dataclass(kw_only=True)
class WaterOutage(DataObject):
    __schema_name__ = 'WaterOutage'
    area: str | None
    case_id: str | None
    county_code: str | None
    daily_from: str | None
    daily_to: str | None
    district: str | None
    ends_at: datetime | None
    first_seen_at: datetime | None
    households: int | None
    kind: str | None
    last_seen_at: datetime | None
    low_pressure_area: str | None
    low_pressure_reason: str | None
    published_on: date | None
    reason: str | None
    starts_at: datetime | None
    url: str | None


@dataclass(kw_only=True)
class WaterOutageTaipei(DataObject):
    __schema_name__ = 'WaterOutageTaipei'
    area: str | None
    case_id: str | None
    county_code: str | None
    daily_from: str | None
    daily_to: str | None
    district: str | None
    ends_at: datetime | None
    first_seen_at: datetime | None
    households: int | None
    kind: str | None
    last_seen_at: datetime | None
    low_pressure_area: str | None
    low_pressure_reason: str | None
    published_on: date | None
    reason: str | None
    starts_at: datetime | None
    url: str | None


__all__ = ['AqiForecast', 'AqiObs', 'AqiObsSite', 'ReservoirObs', 'ReservoirObsSite', 'RiverLevel', 'RiverLevelSite', 'RiverQuality', 'RiverQualitySite', 'Waste', 'WaterOutage', 'WaterOutageTaipei']
