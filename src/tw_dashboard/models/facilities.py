"""Facilities models"""

from __future__ import annotations

from dataclasses import dataclass

from ..model import DataObject


@dataclass(kw_only=True)
class ChildcareCenter(DataObject):
    address: str | None
    county_code: str | None
    facility_id: str | None
    lat: float | None
    lon: float | None
    name: str | None


@dataclass(kw_only=True)
class Library(DataObject):
    address: str | None
    county_code: str | None
    lat: float | None
    lng: float | None
    name: str | None
    town: str | None


@dataclass(kw_only=True)
class PublicToilet(DataObject):
    county_code: str | None
    diaper: bool | None
    grade: str | None
    lat: float | None
    lng: float | None
    name: str | None
    number: str | None
    place_type: str | None
    type: str | None


@dataclass(kw_only=True)
class School(DataObject):
    address: str | None
    code: str | None
    county_code: str | None
    is_public: bool | None
    level: str | None
    name: str | None
    school_id: str | None
    school_year: int | None


@dataclass(kw_only=True)
class SchoolStudents(DataObject):
    classes: int | None
    county_code: str | None
    level: str | None
    school_year: int | None
    students: int | None
    teachers: int | None


@dataclass(kw_only=True)
class SportsVenue(DataObject):
    category: str | None
    county_code: str | None
    lat: float | None
    lng: float | None
    name: str | None
    open_status: str | None
    town: str | None


@dataclass(kw_only=True)
class TourismAttraction(DataObject):
    address: str | None
    attraction_id: str | None
    classes: str | None
    county_code: str | None
    description: str | None
    free: bool | None
    lat: float | None
    lon: float | None
    name: str | None
    status: int | None
    town: str | None


@dataclass(kw_only=True)
class TourismHotel(DataObject):
    address: str | None
    capacity: int | None
    class_: int | None
    county_code: str | None
    highest_price: int | None
    hotel_id: str | None
    lat: float | None
    lon: float | None
    lowest_price: int | None
    name: str | None
    rooms: int | None
    stars: int | None
    town: str | None


__all__ = ['ChildcareCenter', 'Library', 'PublicToilet', 'School', 'SchoolStudents', 'SportsVenue', 'TourismAttraction', 'TourismHotel']
