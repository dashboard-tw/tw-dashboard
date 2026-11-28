"""Weather models"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date, datetime

from ..model import DataObject


@dataclass(kw_only=True)
class Climate(DataObject):
    __schema_name__ = 'Climate'
    date: date | None
    rain_mm: float | None
    station_id: str | None
    station_name: str | None


@dataclass(kw_only=True)
class ClimateSite(DataObject):
    __schema_name__ = 'ClimateSite'
    end_year: int | None
    month: int | None
    rain_days: float | None
    rain_mm: float | None
    start_year: int | None
    station_id: str | None
    station_name: str | None
    temp_max_c: float | None
    temp_mean_c: float | None
    temp_min_c: float | None


@dataclass(kw_only=True)
class CloudLayer(DataObject):
    __schema_name__ = 'CloudLayer'
    east: float | None
    height: int | None
    north: float | None
    observed_at: datetime | None
    south: float | None
    url: str | None
    west: float | None
    width: int | None


@dataclass(kw_only=True)
class CountyForecast(DataObject):
    __schema_name__ = 'CountyForecast'
    comfort: str | None
    county_code: str | None
    ends_at: datetime | None
    max_temp_c: int | None
    min_temp_c: int | None
    rain_chance_pct: int | None
    starts_at: datetime | None
    weather: str | None
    weather_code: int | None


@dataclass(kw_only=True)
class HealthWeather(DataObject):
    __schema_name__ = 'HealthWeather'


@dataclass(kw_only=True)
class HealthWeatherNow(DataObject):
    __schema_name__ = 'HealthWeatherNow'
    ends_at: datetime | None
    geocode: str | None
    index_value: int | None
    kind: str | None
    max_temp_c: int | None
    min_temp_c: int | None
    starts_at: datetime | None
    warning: str | None


@dataclass(kw_only=True)
class HealthWeatherSite(DataObject):
    __schema_name__ = 'HealthWeatherSite'
    county_code: str | None
    geocode: str | None
    lat: float | None
    lon: float | None
    name: str | None


@dataclass(kw_only=True)
class MarineObs(DataObject):
    __schema_name__ = 'MarineObs'
    air_temp_c: float | None
    observed_at: datetime | None
    pressure_hpa: float | None
    sea_temp_c: float | None
    station_id: str | None
    tide_height_m: float | None
    tide_level: str | None
    wave_dir: str | None
    wave_height_m: float | None
    wave_period_s: float | None
    wind_dir: str | None
    wind_ms: float | None


@dataclass(kw_only=True)
class MarineObsSite(DataObject):
    __schema_name__ = 'MarineObsSite'
    area: str | None
    county_code: str | None
    lat: float | None
    lon: float | None
    name: str | None
    station_id: str | None


@dataclass(kw_only=True)
class RadarImage(DataObject):
    __schema_name__ = 'RadarImage'
    height: int | None
    observed_at: datetime | None
    url: str | None
    width: int | None


@dataclass(kw_only=True)
class RadarLayer(DataObject):
    __schema_name__ = 'RadarLayer'
    east: float | None
    height: int | None
    north: float | None
    observed_at: datetime | None
    south: float | None
    url: str | None
    west: float | None
    width: int | None


@dataclass(kw_only=True)
class RainObs(DataObject):
    __schema_name__ = 'RainObs'
    observed_at: datetime | None
    past10min_mm: float | None
    past12hr_mm: float | None
    past1hr_mm: float | None
    past24hr_mm: float | None
    past2days_mm: float | None
    past3days_mm: float | None
    past3hr_mm: float | None
    past6hr_mm: float | None
    station_id: str | None
    today_mm: float | None


@dataclass(kw_only=True)
class RainObsSite(DataObject):
    __schema_name__ = 'RainObsSite'
    altitude_m: float | None
    county_code: str | None
    lat: float | None
    lon: float | None
    maintainer: str | None
    name: str | None
    station_id: str | None
    town: str | None


@dataclass(kw_only=True)
class SatelliteImage(DataObject):
    __schema_name__ = 'SatelliteImage'
    height: int | None
    observed_at: datetime | None
    url: str | None
    width: int | None


@dataclass(kw_only=True)
class SunMoon(DataObject):
    __schema_name__ = 'SunMoon'
    civil_dawn: str | None
    civil_dusk: str | None
    county_code: str | None
    date: date | None
    moon_transit: str | None
    moon_transit_alt: str | None
    moonrise: str | None
    moonrise_az: int | None
    moonset: str | None
    moonset_az: int | None
    sun_transit: str | None
    sun_transit_alt: str | None
    sunrise: str | None
    sunrise_az: int | None
    sunset: str | None
    sunset_az: int | None


@dataclass(kw_only=True)
class TideForecast(DataObject):
    __schema_name__ = 'TideForecast'


@dataclass(kw_only=True)
class TideForecastNow(DataObject):
    __schema_name__ = 'TideForecastNow'
    at: datetime | None
    height_cm: int | None
    lunar_date: str | None
    station_id: str | None
    tide: str | None
    tide_range: str | None


@dataclass(kw_only=True)
class TideForecastSite(DataObject):
    __schema_name__ = 'TideForecastSite'
    county_code: str | None
    lat: float | None
    lon: float | None
    name: str | None
    station_id: str | None


@dataclass(kw_only=True)
class TownForecast(DataObject):
    __schema_name__ = 'TownForecast'


@dataclass(kw_only=True)
class TownForecastNow(DataObject):
    __schema_name__ = 'TownForecastNow'
    apparent_c: int | None
    beaufort: int | None
    comfort: str | None
    ends_at: datetime | None
    geocode: str | None
    humidity_pct: int | None
    rain_chance_pct: int | None
    starts_at: datetime | None
    temp_c: int | None
    weather: str | None
    weather_code: int | None
    wind_dir: str | None
    wind_ms: int | None


@dataclass(kw_only=True)
class TownForecastSite(DataObject):
    __schema_name__ = 'TownForecastSite'
    county_code: str | None
    geocode: str | None
    lat: float | None
    lon: float | None
    name: str | None


@dataclass(kw_only=True)
class TownForecastWeek(DataObject):
    __schema_name__ = 'TownForecastWeek'


@dataclass(kw_only=True)
class TownForecastWeekNow(DataObject):
    __schema_name__ = 'TownForecastWeekNow'
    beaufort: int | None
    description: str | None
    ends_at: datetime | None
    geocode: str | None
    humidity_pct: int | None
    max_apparent_c: int | None
    max_temp_c: int | None
    min_apparent_c: int | None
    min_temp_c: int | None
    rain_chance_pct: int | None
    starts_at: datetime | None
    uv_level: str | None
    uvi: int | None
    weather: str | None
    weather_code: int | None
    wind_dir: str | None
    wind_ms: int | None


@dataclass(kw_only=True)
class TownForecastWeekSite(DataObject):
    __schema_name__ = 'TownForecastWeekSite'
    county_code: str | None
    geocode: str | None
    lat: float | None
    lon: float | None
    name: str | None


@dataclass(kw_only=True)
class UvObs(DataObject):
    __schema_name__ = 'UvObs'
    observed_at: datetime | None
    site_id: int | None
    uvi: float | None


@dataclass(kw_only=True)
class UvObsSite(DataObject):
    __schema_name__ = 'UvObsSite'
    agency: str | None
    county_code: str | None
    lat: float | None
    lon: float | None
    name: str | None
    site_id: int | None


@dataclass(kw_only=True)
class WeatherAdvisory(DataObject):
    __schema_name__ = 'WeatherAdvisory'
    areas: str | None
    color: str | None
    description: str | None
    effective: datetime | None
    event: str | None
    expires: datetime | None
    headline: str | None
    instruction: str | None
    level: str | None
    onset: datetime | None
    web: str | None


@dataclass(kw_only=True)
class WeatherObs(DataObject):
    __schema_name__ = 'WeatherObs'
    gust_ms: float | None
    high_c: float | None
    humidity_pct: float | None
    low_c: float | None
    observed_at: datetime | None
    pressure_hpa: float | None
    station_id: str | None
    temp_c: float | None
    weather: str | None
    wind_dir_deg: float | None
    wind_ms: float | None


@dataclass(kw_only=True)
class WeatherObsSite(DataObject):
    __schema_name__ = 'WeatherObsSite'
    altitude_m: float | None
    county_code: str | None
    kind: str | None
    lat: float | None
    lon: float | None
    name: str | None
    station_id: str | None
    town: str | None


@dataclass(kw_only=True)
class WeatherWarning(DataObject):
    __schema_name__ = 'WeatherWarning'
    county_code: str | None
    ends_at: datetime | None
    first_seen_at: datetime | None
    last_seen_at: datetime | None
    phenomena: str | None
    significance: str | None
    starts_at: datetime | None


@dataclass(kw_only=True)
class WindLayer(DataObject):
    __schema_name__ = 'WindLayer'
    east: float | None
    height: int | None
    north: float | None
    observed_at: datetime | None
    south: float | None
    url: str | None
    west: float | None
    width: int | None


__all__ = ['Climate', 'ClimateSite', 'CloudLayer', 'CountyForecast', 'HealthWeather', 'HealthWeatherNow', 'HealthWeatherSite', 'MarineObs', 'MarineObsSite', 'RadarImage', 'RadarLayer', 'RainObs', 'RainObsSite', 'SatelliteImage', 'SunMoon', 'TideForecast', 'TideForecastNow', 'TideForecastSite', 'TownForecast', 'TownForecastNow', 'TownForecastSite', 'TownForecastWeek', 'TownForecastWeekNow', 'TownForecastWeekSite', 'UvObs', 'UvObsSite', 'WeatherAdvisory', 'WeatherObs', 'WeatherObsSite', 'WeatherWarning', 'WindLayer']
