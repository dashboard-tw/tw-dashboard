"""Agriculture models"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date, datetime

from ..model import DataObject


@dataclass(kw_only=True)
class CropOutput(DataObject):
    __schema_name__ = 'CropOutput'
    crop: str | None
    output: float | None
    value: float | None
    year: int | None


@dataclass(kw_only=True)
class FarmPrice(DataObject):
    __schema_name__ = 'FarmPrice'
    avg_price: float | None
    category: str | None
    crop: str | None
    markets: int | None
    trade_date: date | None
    volume: float | None


@dataclass(kw_only=True)
class Fishery(DataObject):
    __schema_name__ = 'Fishery'
    area: str | None
    fishery: str | None
    tons: float | None
    year: int | None


@dataclass(kw_only=True)
class FoodRejection(DataObject):
    __schema_name__ = 'FoodRejection'
    disposal: str | None
    hs_code: str | None
    origin: str | None
    product: str | None
    published_on: date | None
    reason: str | None
    received_on: date | None
    rejection_id: str | None


@dataclass(kw_only=True)
class HogTrade(DataObject):
    __schema_name__ = 'HogTrade'
    day: date | None
    head: int | None
    market: str | None
    price: float | None
    weight_kg: float | None


@dataclass(kw_only=True)
class PoultryPrice(DataObject):
    __schema_name__ = 'PoultryPrice'
    broiler_large: float | None
    broiler_retail: float | None
    broiler_small: float | None
    day: date | None
    egg_farm: float | None
    egg_transport: float | None


@dataclass(kw_only=True)
class Shelter(DataObject):
    __schema_name__ = 'Shelter'
    address: str | None
    code: str | None
    county_code: str | None
    disaster_types: str | None
    for_weaker: bool | None
    indoor: bool | None
    is_open: bool | None
    last_seen_at: datetime | None
    lat: float | None
    lon: float | None
    name: str | None
    outdoor: bool | None
    shelter_id: str | None
    town: str | None


@dataclass(kw_only=True)
class ShelterAnimal(DataObject):
    __schema_name__ = 'ShelterAnimal'
    age: str | None
    animal_id: int | None
    body_type: str | None
    colour: str | None
    county_code: str | None
    fetched_at: datetime | None
    kind: str | None
    open_date: date | None
    sex: str | None
    shelter: str | None
    sterilized: bool | None
    variety: str | None


@dataclass(kw_only=True)
class ShelterReport(DataObject):
    __schema_name__ = 'ShelterReport'
    capacity: int | None
    closed_at: datetime | None
    county_code: str | None
    first_seen_at: datetime | None
    last_seen_at: datetime | None
    name: str | None
    opened_at: datetime | None
    project: str | None
    refugees: int | None
    refugees_total: int | None
    reported_at: datetime | None
    shelter_id: str | None
    town: str | None


@dataclass(kw_only=True)
class ShelterStats(DataObject):
    __schema_name__ = 'ShelterStats'
    accepted: int | None
    adopted: int | None
    county_code: str | None
    died: int | None
    euthanized: int | None
    month: date | None


__all__ = ['CropOutput', 'FarmPrice', 'Fishery', 'FoodRejection', 'HogTrade', 'PoultryPrice', 'Shelter', 'ShelterAnimal', 'ShelterReport', 'ShelterStats']
