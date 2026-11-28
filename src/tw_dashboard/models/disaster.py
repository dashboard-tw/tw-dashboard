"""Disaster models"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date, datetime

from ..model import DataObject


@dataclass(kw_only=True)
class DebrisAlert(DataObject):
    __schema_name__ = 'DebrisAlert'
    alert_id: str | None
    alert_type: str | None
    county_code: str | None
    first_seen_at: datetime | None
    last_seen_at: datetime | None
    level: str | None
    name: str | None
    town: str | None
    updated_at: datetime | None
    village: str | None


@dataclass(kw_only=True)
class DisasterAlert(DataObject):
    __schema_name__ = 'DisasterAlert'
    alert_id: str | None
    color: str | None
    county_codes: str | None
    description: str | None
    effective_at: datetime | None
    expires_at: datetime | None
    first_seen_at: datetime | None
    headline: str | None
    kind: str | None
    last_seen_at: datetime | None
    lat: float | None
    level: str | None
    lon: float | None
    msg_type: str | None
    sender: str | None
    sent_at: datetime | None
    supersedes: str | None
    url: str | None


@dataclass(kw_only=True)
class Earthquake(DataObject):
    __schema_name__ = 'Earthquake'
    content: str | None
    county_intensities: str | None
    depth_km: float | None
    earthquake_no: int | None
    image_url: str | None
    issued_at: datetime | None
    lat: float | None
    location: str | None
    lon: float | None
    magnitude: float | None
    max_intensity: str | None
    origin_time: datetime | None
    report_color: str | None
    report_id: str | None
    report_url: str | None


@dataclass(kw_only=True)
class EarthquakeLocal(DataObject):
    __schema_name__ = 'EarthquakeLocal'
    content: str | None
    county_intensities: str | None
    depth_km: float | None
    earthquake_no: int | None
    image_url: str | None
    issued_at: datetime | None
    lat: float | None
    location: str | None
    lon: float | None
    magnitude: float | None
    max_intensity: str | None
    origin_time: datetime | None
    report_color: str | None
    report_id: str | None
    report_url: str | None


@dataclass(kw_only=True)
class FireIncident(DataObject):
    __schema_name__ = 'FireIncident'
    arrived_at: datetime | None
    case_id: str | None
    cause: str | None
    county_code: str | None
    deaths: int | None
    injuries: int | None
    reported_at: datetime | None
    town: str | None


@dataclass(kw_only=True)
class FloodSensor(DataObject):
    __schema_name__ = 'FloodSensor'
    depth_cm: float | None
    observed_at: datetime | None
    station_code: str | None


@dataclass(kw_only=True)
class FloodSensorSite(DataObject):
    __schema_name__ = 'FloodSensorSite'
    authority: str | None
    county_code: str | None
    lat: float | None
    lon: float | None
    name: str | None
    station_code: str | None


@dataclass(kw_only=True)
class Tsunami(DataObject):
    __schema_name__ = 'Tsunami'
    content: str | None
    depth_km: float | None
    issued_at: datetime | None
    lat: float | None
    location: str | None
    lon: float | None
    magnitude: float | None
    origin_time: datetime | None
    report_color: str | None
    report_seq: int | None
    report_type: str | None
    report_url: str | None
    source: str | None
    tsunami_no: int | None
    valid_until: datetime | None


@dataclass(kw_only=True)
class TyphoonTrack(DataObject):
    __schema_name__ = 'TyphoonTrack'
    forecast_hour: int | None
    issued_at: datetime | None
    kind: str | None
    lat: float | None
    lon: float | None
    max_gust_ms: int | None
    max_wind_ms: int | None
    moving_dir: str | None
    moving_speed_kmh: int | None
    name_en: str | None
    name_zh: str | None
    note: str | None
    pressure_hpa: int | None
    radius10_km: int | None
    radius70_km: int | None
    radius7_km: int | None
    ty_no: int | None
    typhoon_id: str | None
    valid_at: datetime | None


@dataclass(kw_only=True)
class TyphoonWarning(DataObject):
    __schema_name__ = 'TyphoonWarning'
    alert: str | None
    areas: str | None
    effective_at: datetime | None
    expires_at: datetime | None
    name_en: str | None
    name_zh: str | None
    sections: str | None
    ty_no: int | None
    url: str | None
    warning_no: int | None


@dataclass(kw_only=True)
class WorkClosure(DataObject):
    __schema_name__ = 'WorkClosure'
    announced_at: datetime | None
    county_code: str | None
    day: date | None
    first_seen_at: datetime | None
    last_seen_at: datetime | None
    level: int | None
    status: str | None


__all__ = ['DebrisAlert', 'DisasterAlert', 'Earthquake', 'EarthquakeLocal', 'FireIncident', 'FloodSensor', 'FloodSensorSite', 'Tsunami', 'TyphoonTrack', 'TyphoonWarning', 'WorkClosure']
