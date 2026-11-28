"""Transport models"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date, datetime

from ..model import DataObject


@dataclass(kw_only=True)
class BikeAvailability(DataObject):
    __schema_name__ = 'BikeAvailability'
    bikes: int | None
    county_code: str | None
    docks: int | None
    empty_stations: int | None
    full_stations: int | None
    observed_at: datetime | None
    stations: int | None


@dataclass(kw_only=True)
class BikeAvailabilityNow(DataObject):
    __schema_name__ = 'BikeAvailabilityNow'
    bikes: int | None
    docks: int | None
    ebikes: int | None
    fetched_at: datetime | None
    station_uid: str | None
    status: int | None
    updated_at: datetime | None


@dataclass(kw_only=True)
class BikeAvailabilitySite(DataObject):
    __schema_name__ = 'BikeAvailabilitySite'
    address: str | None
    capacity: int | None
    city: str | None
    county_code: str | None
    lat: float | None
    lon: float | None
    name: str | None
    service_type: int | None
    station_uid: str | None


@dataclass(kw_only=True)
class BusStop(DataObject):
    __schema_name__ = 'BusStop'
    county_code: str | None
    lat: float | None
    lng: float | None
    name: str | None
    station_id: str | None
    stop_uid: str | None


@dataclass(kw_only=True)
class CarPark(DataObject):
    __schema_name__ = 'CarPark'
    address: str | None
    car_park_id: str | None
    county_code: str | None
    lat: float | None
    lng: float | None
    name: str | None
    total_spaces: int | None


@dataclass(kw_only=True)
class EvLive(DataObject):
    __schema_name__ = 'EvLive'
    broken: int | None
    county_code: str | None
    free: int | None
    in_use: int | None
    observed_at: datetime | None


@dataclass(kw_only=True)
class EvLiveNow(DataObject):
    __schema_name__ = 'EvLiveNow'
    broken: int | None
    fetched_at: datetime | None
    free: int | None
    in_use: int | None
    station_id: str | None
    updated_at: datetime | None


@dataclass(kw_only=True)
class EvLiveSite(DataObject):
    __schema_name__ = 'EvLiveSite'
    ac_connectors: int | None
    charging_points: int | None
    charging_rate: str | None
    connector_types: str | None
    county_code: str | None
    dc_connectors: int | None
    lat: float | None
    lon: float | None
    name: str | None
    operation_type: int | None
    parking_rate: str | None
    service_time: str | None
    spaces: int | None
    station_id: str | None


@dataclass(kw_only=True)
class Flight(DataObject):
    __schema_name__ = 'Flight'
    actual_at: datetime | None
    airline_id: str | None
    airline_name: str | None
    airport_id: str | None
    cargo: bool | None
    direction: str | None
    estimated_at: datetime | None
    flight_date: date | None
    flight_no: str | None
    last_seen_at: datetime | None
    other_airport: str | None
    remark: str | None
    scheduled_at: datetime | None
    status: str | None


@dataclass(kw_only=True)
class FlightSite(DataObject):
    __schema_name__ = 'FlightSite'
    airport_id: str | None
    city: str | None
    country: str | None
    county_code: str | None
    lat: float | None
    lon: float | None
    name: str | None


@dataclass(kw_only=True)
class FreewayTraffic(DataObject):
    __schema_name__ = 'FreewayTraffic'
    level: int | None
    observed_at: datetime | None
    section_id: str | None
    speed_kmh: int | None
    travel_time_s: int | None


@dataclass(kw_only=True)
class FreewayTrafficSite(DataObject):
    __schema_name__ = 'FreewayTrafficSite'
    county_code: str | None
    direction: str | None
    end_name: str | None
    length_km: float | None
    name: str | None
    road_name: str | None
    section_id: str | None
    speed_limit: int | None
    start_name: str | None


@dataclass(kw_only=True)
class RailAlert(DataObject):
    __schema_name__ = 'RailAlert'
    alert_id: str | None
    description: str | None
    ends_at: datetime | None
    first_seen_at: datetime | None
    last_seen_at: datetime | None
    level: int | None
    lines: str | None
    operator: str | None
    published_at: datetime | None
    reason: str | None
    starts_at: datetime | None
    stations: str | None
    status: int | None
    title: str | None
    updated_at: datetime | None


@dataclass(kw_only=True)
class TrafficAccident(DataObject):
    __schema_name__ = 'TrafficAccident'
    accident_id: str | None
    accident_type: str | None
    cause: str | None
    county_code: str | None
    deaths: int | None
    injuries: int | None
    lat: float | None
    light: str | None
    lon: float | None
    occurred_at: datetime | None
    place: str | None
    police: str | None
    road_class: str | None
    speed_limit: int | None
    vehicle: str | None
    weather: str | None


@dataclass(kw_only=True)
class TraLive(DataObject):
    __schema_name__ = 'TraLive'
    avg_delay_min: float | None
    delayed: int | None
    max_delay_min: int | None
    observed_at: datetime | None
    running: int | None


@dataclass(kw_only=True)
class TraLiveNow(DataObject):
    __schema_name__ = 'TraLiveNow'
    delay_min: int | None
    station_id: str | None
    station_name: str | None
    station_status: int | None
    train_no: str | None
    train_type: str | None
    updated_at: datetime | None


@dataclass(kw_only=True)
class TraLiveSite(DataObject):
    __schema_name__ = 'TraLiveSite'
    address: str | None
    county_code: str | None
    lat: float | None
    lon: float | None
    name: str | None
    station_id: str | None


__all__ = ['BikeAvailability', 'BikeAvailabilityNow', 'BikeAvailabilitySite', 'BusStop', 'CarPark', 'EvLive', 'EvLiveNow', 'EvLiveSite', 'Flight', 'FlightSite', 'FreewayTraffic', 'FreewayTrafficSite', 'RailAlert', 'TraLive', 'TraLiveNow', 'TraLiveSite', 'TrafficAccident']
