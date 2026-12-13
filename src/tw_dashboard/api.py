"""Dashboard API operations"""
from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any, Literal

from . import models
from .utils import MISSING, _Missing


class APIMethods(ABC):
    """API operations"""

    @abstractmethod
    async def _call_operation(self, method: str, path: str, arguments: dict[str, Any], *, parameters: tuple[tuple[str, str, bool], ...] = (), response_type: Any = Any, meta_type: Any = None, body: Any = MISSING, body_type: Any = Any, body_required: bool = False, form: bool = False, origin: bool = False, binary: bool = False, detailed: bool = False, force: bool = False, **request_options: Any) -> Any:
        """Call an operation"""
        raise NotImplementedError("An API client must implement _call_operation.")

    async def get_token(self, *, body: models.GetTokenBody | dict[str, Any], detailed: bool = False, force: bool = False, **request_options: Any) -> models.Token:
        """Get token"""
        return await self._call_operation('POST', '/auth/token', {}, response_type=models.Token, body_type=models.GetTokenBody, body_required=True, form=True, body=body, detailed=detailed, force=force, **request_options)

    async def get_embed_code(self, *, slug: str, county: str | _Missing=MISSING, theme: Literal['light', 'dark'] | _Missing=MISSING, width: int | _Missing=MISSING, height: int | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> Any:
        """Get embed code"""
        return await self._call_operation('GET', '/components/{slug}/embed', {'slug': slug, 'county': county, 'theme': theme, 'width': width, 'height': height}, parameters=(('slug', 'path', True), ('county', 'query', False), ('theme', 'query', False), ('width', 'query', False), ('height', 'query', False)), body=MISSING, detailed=detailed, force=force, **request_options)

    async def list_datasets(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.DatasetSummary]:
        """List datasets"""
        return await self._call_operation('GET', '/datasets', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=list[models.DatasetSummary], meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_aed(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeAedData:
        """Describe aed"""
        return await self._call_operation('GET', '/datasets/aed', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeAedData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_aed(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.Aed]:
        """Latest aed"""
        return await self._call_operation('GET', '/datasets/aed/latest', {'county': county, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.Aed], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_aqi_forecast(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeAqiForecastData:
        """Describe aqi forecast"""
        return await self._call_operation('GET', '/datasets/aqi_forecast', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeAqiForecastData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def history_aqi_forecast(self, *, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.AqiForecast]:
        """History aqi forecast"""
        return await self._call_operation('GET', '/datasets/aqi_forecast/history', {'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('from', 'query', False), ('to', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.AqiForecast], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_aqi_forecast(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.AqiForecast]:
        """Latest aqi forecast"""
        return await self._call_operation('GET', '/datasets/aqi_forecast/latest', {'format': format, 'If-None-Match': if_none_match}, parameters=(('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.AqiForecast], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_aqi_obs(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeAqiObsData:
        """Describe aqi obs"""
        return await self._call_operation('GET', '/datasets/aqi_obs', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeAqiObsData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def history_aqi_obs(self, *, county: str | _Missing=MISSING, site: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.AqiObs]:
        """History aqi obs"""
        return await self._call_operation('GET', '/datasets/aqi_obs/history', {'county': county, 'site': site, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('site', 'query', False), ('from', 'query', False), ('to', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.AqiObs], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_aqi_obs(self, *, county: str | _Missing=MISSING, site: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.AqiObs]:
        """Latest aqi obs"""
        return await self._call_operation('GET', '/datasets/aqi_obs/latest', {'county': county, 'site': site, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('site', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.AqiObs], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def sites_aqi_obs(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.AqiObsSite]:
        """Sites aqi obs"""
        return await self._call_operation('GET', '/datasets/aqi_obs/sites', {'county': county, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.AqiObsSite], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_bike_availability(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeBikeAvailabilityData:
        """Describe bike availability"""
        return await self._call_operation('GET', '/datasets/bike_availability', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeBikeAvailabilityData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def history_bike_availability(self, *, county: str | _Missing=MISSING, site: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.BikeAvailability]:
        """History bike availability"""
        return await self._call_operation('GET', '/datasets/bike_availability/history', {'county': county, 'site': site, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('site', 'query', False), ('from', 'query', False), ('to', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.BikeAvailability], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_bike_availability(self, *, county: str | _Missing=MISSING, site: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.BikeAvailabilityNow]:
        """Latest bike availability"""
        return await self._call_operation('GET', '/datasets/bike_availability/latest', {'county': county, 'site': site, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('site', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.BikeAvailabilityNow], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def sites_bike_availability(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.BikeAvailabilitySite]:
        """Sites bike availability"""
        return await self._call_operation('GET', '/datasets/bike_availability/sites', {'county': county, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.BikeAvailabilitySite], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_building_permit(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeBuildingPermitData:
        """Describe building permit"""
        return await self._call_operation('GET', '/datasets/building_permit', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeBuildingPermitData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_building_permit(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.BuildingPermit]:
        """Latest building permit"""
        return await self._call_operation('GET', '/datasets/building_permit/latest', {'format': format, 'If-None-Match': if_none_match}, parameters=(('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.BuildingPermit], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_bus_stop(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeBusStopData:
        """Describe bus stop"""
        return await self._call_operation('GET', '/datasets/bus_stop', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeBusStopData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_bus_stop(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.BusStop]:
        """Latest bus stop"""
        return await self._call_operation('GET', '/datasets/bus_stop/latest', {'county': county, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.BusStop], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_cancer_incidence(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeCancerIncidenceData:
        """Describe cancer incidence"""
        return await self._call_operation('GET', '/datasets/cancer_incidence', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeCancerIncidenceData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_cancer_incidence(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.CancerIncidence]:
        """Latest cancer incidence"""
        return await self._call_operation('GET', '/datasets/cancer_incidence/latest', {'format': format, 'If-None-Match': if_none_match}, parameters=(('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.CancerIncidence], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_car_park(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeCarParkData:
        """Describe car park"""
        return await self._call_operation('GET', '/datasets/car_park', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeCarParkData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_car_park(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.CarPark]:
        """Latest car park"""
        return await self._call_operation('GET', '/datasets/car_park/latest', {'county': county, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.CarPark], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_childcare_center(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeChildcareCenterData:
        """Describe childcare center"""
        return await self._call_operation('GET', '/datasets/childcare_center', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeChildcareCenterData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_childcare_center(self, *, county: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.ChildcareCenter]:
        """Latest childcare center"""
        return await self._call_operation('GET', '/datasets/childcare_center/latest', {'county': county, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.ChildcareCenter], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_climate(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeClimateData:
        """Describe climate"""
        return await self._call_operation('GET', '/datasets/climate', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeClimateData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def history_climate(self, *, site: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.Climate]:
        """History climate"""
        return await self._call_operation('GET', '/datasets/climate/history', {'site': site, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('site', 'query', False), ('from', 'query', False), ('to', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.Climate], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_climate(self, *, site: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.Climate]:
        """Latest climate"""
        return await self._call_operation('GET', '/datasets/climate/latest', {'site': site, 'format': format, 'If-None-Match': if_none_match}, parameters=(('site', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.Climate], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def sites_climate(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.ClimateSite]:
        """Sites climate"""
        return await self._call_operation('GET', '/datasets/climate/sites', {'format': format, 'If-None-Match': if_none_match}, parameters=(('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.ClimateSite], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_cloud_layer(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeCloudLayerData:
        """Describe cloud layer"""
        return await self._call_operation('GET', '/datasets/cloud_layer', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeCloudLayerData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def history_cloud_layer(self, *, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.CloudLayer]:
        """History cloud layer"""
        return await self._call_operation('GET', '/datasets/cloud_layer/history', {'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('from', 'query', False), ('to', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.CloudLayer], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_cloud_layer(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.CloudLayer]:
        """Latest cloud layer"""
        return await self._call_operation('GET', '/datasets/cloud_layer/latest', {'format': format, 'If-None-Match': if_none_match}, parameters=(('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.CloudLayer], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_county_forecast(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeCountyForecastData:
        """Describe county forecast"""
        return await self._call_operation('GET', '/datasets/county_forecast', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeCountyForecastData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def history_county_forecast(self, *, county: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.CountyForecast]:
        """History county forecast"""
        return await self._call_operation('GET', '/datasets/county_forecast/history', {'county': county, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('from', 'query', False), ('to', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.CountyForecast], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_county_forecast(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.CountyForecast]:
        """Latest county forecast"""
        return await self._call_operation('GET', '/datasets/county_forecast/latest', {'county': county, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.CountyForecast], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_crime_month(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeCrimeMonthData:
        """Describe crime month"""
        return await self._call_operation('GET', '/datasets/crime_month', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeCrimeMonthData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def history_crime_month(self, *, county: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.CrimeMonth]:
        """History crime month"""
        return await self._call_operation('GET', '/datasets/crime_month/history', {'county': county, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('from', 'query', False), ('to', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.CrimeMonth], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_crime_month(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.CrimeMonth]:
        """Latest crime month"""
        return await self._call_operation('GET', '/datasets/crime_month/latest', {'county': county, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.CrimeMonth], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_crop_output(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeCropOutputData:
        """Describe crop output"""
        return await self._call_operation('GET', '/datasets/crop_output', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeCropOutputData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_crop_output(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.CropOutput]:
        """Latest crop output"""
        return await self._call_operation('GET', '/datasets/crop_output/latest', {'format': format, 'If-None-Match': if_none_match}, parameters=(('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.CropOutput], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_death_cause(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeDeathCauseData:
        """Describe death cause"""
        return await self._call_operation('GET', '/datasets/death_cause', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeDeathCauseData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_death_cause(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.DeathCause]:
        """Latest death cause"""
        return await self._call_operation('GET', '/datasets/death_cause/latest', {'county': county, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.DeathCause], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_debris_alert(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeDebrisAlertData:
        """Describe debris alert"""
        return await self._call_operation('GET', '/datasets/debris_alert', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeDebrisAlertData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def history_debris_alert(self, *, county: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.DebrisAlert]:
        """History debris alert"""
        return await self._call_operation('GET', '/datasets/debris_alert/history', {'county': county, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('from', 'query', False), ('to', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.DebrisAlert], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_debris_alert(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.DebrisAlert]:
        """Latest debris alert"""
        return await self._call_operation('GET', '/datasets/debris_alert/latest', {'county': county, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.DebrisAlert], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_dengue_daily(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeDengueDailyData:
        """Describe dengue daily"""
        return await self._call_operation('GET', '/datasets/dengue_daily', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeDengueDailyData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def history_dengue_daily(self, *, county: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.DengueDaily]:
        """History dengue daily"""
        return await self._call_operation('GET', '/datasets/dengue_daily/history', {'county': county, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('from', 'query', False), ('to', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.DengueDaily], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_dengue_daily(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.DengueDaily]:
        """Latest dengue daily"""
        return await self._call_operation('GET', '/datasets/dengue_daily/latest', {'county': county, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.DengueDaily], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_disaster_alert(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeDisasterAlertData:
        """Describe disaster alert"""
        return await self._call_operation('GET', '/datasets/disaster_alert', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeDisasterAlertData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def history_disaster_alert(self, *, county: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.DisasterAlert]:
        """History disaster alert"""
        return await self._call_operation('GET', '/datasets/disaster_alert/history', {'county': county, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('from', 'query', False), ('to', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.DisasterAlert], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_disaster_alert(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.DisasterAlert]:
        """Latest disaster alert"""
        return await self._call_operation('GET', '/datasets/disaster_alert/latest', {'county': county, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.DisasterAlert], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_drug_claim(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeDrugClaimData:
        """Describe drug claim"""
        return await self._call_operation('GET', '/datasets/drug_claim', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeDrugClaimData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_drug_claim(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.DrugClaim]:
        """Latest drug claim"""
        return await self._call_operation('GET', '/datasets/drug_claim/latest', {'format': format, 'If-None-Match': if_none_match}, parameters=(('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.DrugClaim], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_earthquake(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeEarthquakeData:
        """Describe earthquake"""
        return await self._call_operation('GET', '/datasets/earthquake', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeEarthquakeData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def history_earthquake(self, *, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.Earthquake]:
        """History earthquake"""
        return await self._call_operation('GET', '/datasets/earthquake/history', {'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('from', 'query', False), ('to', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.Earthquake], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_earthquake(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.Earthquake]:
        """Latest earthquake"""
        return await self._call_operation('GET', '/datasets/earthquake/latest', {'format': format, 'If-None-Match': if_none_match}, parameters=(('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.Earthquake], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_earthquake_local(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeEarthquakeLocalData:
        """Describe earthquake local"""
        return await self._call_operation('GET', '/datasets/earthquake_local', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeEarthquakeLocalData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def history_earthquake_local(self, *, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.EarthquakeLocal]:
        """History earthquake local"""
        return await self._call_operation('GET', '/datasets/earthquake_local/history', {'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('from', 'query', False), ('to', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.EarthquakeLocal], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_earthquake_local(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.EarthquakeLocal]:
        """Latest earthquake local"""
        return await self._call_operation('GET', '/datasets/earthquake_local/latest', {'format': format, 'If-None-Match': if_none_match}, parameters=(('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.EarthquakeLocal], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_econ_indicator(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeEconIndicatorData:
        """Describe econ indicator"""
        return await self._call_operation('GET', '/datasets/econ_indicator', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeEconIndicatorData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def history_econ_indicator(self, *, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.EconIndicator]:
        """History econ indicator"""
        return await self._call_operation('GET', '/datasets/econ_indicator/history', {'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('from', 'query', False), ('to', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.EconIndicator], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_econ_indicator(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.EconIndicator]:
        """Latest econ indicator"""
        return await self._call_operation('GET', '/datasets/econ_indicator/latest', {'format': format, 'If-None-Match': if_none_match}, parameters=(('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.EconIndicator], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_election(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeElectionData:
        """Describe election"""
        return await self._call_operation('GET', '/datasets/election', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeElectionData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_election(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.Election]:
        """Latest election"""
        return await self._call_operation('GET', '/datasets/election/latest', {'format': format, 'If-None-Match': if_none_match}, parameters=(('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.Election], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_election_live(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeElectionLiveData:
        """Describe election live"""
        return await self._call_operation('GET', '/datasets/election_live', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeElectionLiveData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_election_live(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.ElectionLive]:
        """Latest election live"""
        return await self._call_operation('GET', '/datasets/election_live/latest', {'county': county, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.ElectionLive], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_er_crowding(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeErCrowdingData:
        """Describe er crowding"""
        return await self._call_operation('GET', '/datasets/er_crowding', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeErCrowdingData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_er_crowding(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.ErCrowding]:
        """Latest er crowding"""
        return await self._call_operation('GET', '/datasets/er_crowding/latest', {'county': county, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.ErCrowding], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_ev_live(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeEvLiveData:
        """Describe ev live"""
        return await self._call_operation('GET', '/datasets/ev_live', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeEvLiveData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def history_ev_live(self, *, county: str | _Missing=MISSING, site: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.EvLive]:
        """History ev live"""
        return await self._call_operation('GET', '/datasets/ev_live/history', {'county': county, 'site': site, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('site', 'query', False), ('from', 'query', False), ('to', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.EvLive], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_ev_live(self, *, county: str | _Missing=MISSING, site: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.EvLiveNow]:
        """Latest ev live"""
        return await self._call_operation('GET', '/datasets/ev_live/latest', {'county': county, 'site': site, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('site', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.EvLiveNow], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def sites_ev_live(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.EvLiveSite]:
        """Sites ev live"""
        return await self._call_operation('GET', '/datasets/ev_live/sites', {'county': county, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.EvLiveSite], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_farm_price(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeFarmPriceData:
        """Describe farm price"""
        return await self._call_operation('GET', '/datasets/farm_price', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeFarmPriceData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def history_farm_price(self, *, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.FarmPrice]:
        """History farm price"""
        return await self._call_operation('GET', '/datasets/farm_price/history', {'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('from', 'query', False), ('to', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.FarmPrice], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_farm_price(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.FarmPrice]:
        """Latest farm price"""
        return await self._call_operation('GET', '/datasets/farm_price/latest', {'format': format, 'If-None-Match': if_none_match}, parameters=(('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.FarmPrice], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_fire_incident(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeFireIncidentData:
        """Describe fire incident"""
        return await self._call_operation('GET', '/datasets/fire_incident', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeFireIncidentData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def history_fire_incident(self, *, county: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.FireIncident]:
        """History fire incident"""
        return await self._call_operation('GET', '/datasets/fire_incident/history', {'county': county, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('from', 'query', False), ('to', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.FireIncident], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_fire_incident(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.FireIncident]:
        """Latest fire incident"""
        return await self._call_operation('GET', '/datasets/fire_incident/latest', {'county': county, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.FireIncident], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_fishery(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeFisheryData:
        """Describe fishery"""
        return await self._call_operation('GET', '/datasets/fishery', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeFisheryData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_fishery(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.Fishery]:
        """Latest fishery"""
        return await self._call_operation('GET', '/datasets/fishery/latest', {'format': format, 'If-None-Match': if_none_match}, parameters=(('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.Fishery], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_flight(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeFlightData:
        """Describe flight"""
        return await self._call_operation('GET', '/datasets/flight', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeFlightData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def history_flight(self, *, county: str | _Missing=MISSING, site: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.Flight]:
        """History flight"""
        return await self._call_operation('GET', '/datasets/flight/history', {'county': county, 'site': site, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('site', 'query', False), ('from', 'query', False), ('to', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.Flight], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_flight(self, *, county: str | _Missing=MISSING, site: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.Flight]:
        """Latest flight"""
        return await self._call_operation('GET', '/datasets/flight/latest', {'county': county, 'site': site, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('site', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.Flight], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def sites_flight(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.FlightSite]:
        """Sites flight"""
        return await self._call_operation('GET', '/datasets/flight/sites', {'county': county, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.FlightSite], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_flood_sensor(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeFloodSensorData:
        """Describe flood sensor"""
        return await self._call_operation('GET', '/datasets/flood_sensor', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeFloodSensorData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def history_flood_sensor(self, *, county: str | _Missing=MISSING, site: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.FloodSensor]:
        """History flood sensor"""
        return await self._call_operation('GET', '/datasets/flood_sensor/history', {'county': county, 'site': site, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('site', 'query', False), ('from', 'query', False), ('to', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.FloodSensor], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_flood_sensor(self, *, county: str | _Missing=MISSING, site: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.FloodSensor]:
        """Latest flood sensor"""
        return await self._call_operation('GET', '/datasets/flood_sensor/latest', {'county': county, 'site': site, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('site', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.FloodSensor], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def sites_flood_sensor(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.FloodSensorSite]:
        """Sites flood sensor"""
        return await self._call_operation('GET', '/datasets/flood_sensor/sites', {'county': county, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.FloodSensorSite], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_food_rejection(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeFoodRejectionData:
        """Describe food rejection"""
        return await self._call_operation('GET', '/datasets/food_rejection', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeFoodRejectionData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def history_food_rejection(self, *, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.FoodRejection]:
        """History food rejection"""
        return await self._call_operation('GET', '/datasets/food_rejection/history', {'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('from', 'query', False), ('to', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.FoodRejection], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_food_rejection(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.FoodRejection]:
        """Latest food rejection"""
        return await self._call_operation('GET', '/datasets/food_rejection/latest', {'format': format, 'If-None-Match': if_none_match}, parameters=(('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.FoodRejection], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_foreign_resident(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeForeignResidentData:
        """Describe foreign resident"""
        return await self._call_operation('GET', '/datasets/foreign_resident', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeForeignResidentData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def history_foreign_resident(self, *, county: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.ForeignResident]:
        """History foreign resident"""
        return await self._call_operation('GET', '/datasets/foreign_resident/history', {'county': county, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('from', 'query', False), ('to', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.ForeignResident], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_foreign_resident(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.ForeignResident]:
        """Latest foreign resident"""
        return await self._call_operation('GET', '/datasets/foreign_resident/latest', {'county': county, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.ForeignResident], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_freeway_traffic(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeFreewayTrafficData:
        """Describe freeway traffic"""
        return await self._call_operation('GET', '/datasets/freeway_traffic', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeFreewayTrafficData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def history_freeway_traffic(self, *, county: str | _Missing=MISSING, site: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.FreewayTraffic]:
        """History freeway traffic"""
        return await self._call_operation('GET', '/datasets/freeway_traffic/history', {'county': county, 'site': site, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('site', 'query', False), ('from', 'query', False), ('to', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.FreewayTraffic], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_freeway_traffic(self, *, county: str | _Missing=MISSING, site: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.FreewayTraffic]:
        """Latest freeway traffic"""
        return await self._call_operation('GET', '/datasets/freeway_traffic/latest', {'county': county, 'site': site, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('site', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.FreewayTraffic], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def sites_freeway_traffic(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.FreewayTrafficSite]:
        """Sites freeway traffic"""
        return await self._call_operation('GET', '/datasets/freeway_traffic/sites', {'county': county, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.FreewayTrafficSite], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_fuel_price(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeFuelPriceData:
        """Describe fuel price"""
        return await self._call_operation('GET', '/datasets/fuel_price', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeFuelPriceData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def history_fuel_price(self, *, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.FuelPrice]:
        """History fuel price"""
        return await self._call_operation('GET', '/datasets/fuel_price/history', {'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('from', 'query', False), ('to', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.FuelPrice], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_fuel_price(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.FuelPrice]:
        """Latest fuel price"""
        return await self._call_operation('GET', '/datasets/fuel_price/latest', {'format': format, 'If-None-Match': if_none_match}, parameters=(('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.FuelPrice], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_fuel_station(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeFuelStationData:
        """Describe fuel station"""
        return await self._call_operation('GET', '/datasets/fuel_station', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeFuelStationData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_fuel_station(self, *, county: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.FuelStation]:
        """Latest fuel station"""
        return await self._call_operation('GET', '/datasets/fuel_station/latest', {'county': county, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.FuelStation], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_health_weather(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeHealthWeatherData:
        """Describe health weather"""
        return await self._call_operation('GET', '/datasets/health_weather', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeHealthWeatherData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_health_weather(self, *, county: str | _Missing=MISSING, site: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.HealthWeatherNow]:
        """Latest health weather"""
        return await self._call_operation('GET', '/datasets/health_weather/latest', {'county': county, 'site': site, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('site', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.HealthWeatherNow], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def sites_health_weather(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.HealthWeatherSite]:
        """Sites health weather"""
        return await self._call_operation('GET', '/datasets/health_weather/sites', {'county': county, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.HealthWeatherSite], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_hog_trade(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeHogTradeData:
        """Describe hog trade"""
        return await self._call_operation('GET', '/datasets/hog_trade', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeHogTradeData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def history_hog_trade(self, *, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.HogTrade]:
        """History hog trade"""
        return await self._call_operation('GET', '/datasets/hog_trade/history', {'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('from', 'query', False), ('to', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.HogTrade], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_hog_trade(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.HogTrade]:
        """Latest hog trade"""
        return await self._call_operation('GET', '/datasets/hog_trade/latest', {'format': format, 'If-None-Match': if_none_match}, parameters=(('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.HogTrade], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_home_care(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeHomeCareData:
        """Describe home care"""
        return await self._call_operation('GET', '/datasets/home_care', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeHomeCareData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_home_care(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.HomeCare]:
        """Latest home care"""
        return await self._call_operation('GET', '/datasets/home_care/latest', {'county': county, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.HomeCare], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_imaging_device(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeImagingDeviceData:
        """Describe imaging device"""
        return await self._call_operation('GET', '/datasets/imaging_device', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeImagingDeviceData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_imaging_device(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.ImagingDevice]:
        """Latest imaging device"""
        return await self._call_operation('GET', '/datasets/imaging_device/latest', {'county': county, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.ImagingDevice], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_income_town(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeIncomeTownData:
        """Describe income town"""
        return await self._call_operation('GET', '/datasets/income_town', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeIncomeTownData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def history_income_town(self, *, county: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.IncomeTown]:
        """History income town"""
        return await self._call_operation('GET', '/datasets/income_town/history', {'county': county, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('from', 'query', False), ('to', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.IncomeTown], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_income_town(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.IncomeTown]:
        """Latest income town"""
        return await self._call_operation('GET', '/datasets/income_town/latest', {'county': county, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.IncomeTown], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_industry_stat(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeIndustryStatData:
        """Describe industry stat"""
        return await self._call_operation('GET', '/datasets/industry_stat', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeIndustryStatData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_industry_stat(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.IndustryStat]:
        """Latest industry stat"""
        return await self._call_operation('GET', '/datasets/industry_stat/latest', {'format': format, 'If-None-Match': if_none_match}, parameters=(('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.IndustryStat], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_library(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeLibraryData:
        """Describe library"""
        return await self._call_operation('GET', '/datasets/library', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeLibraryData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_library(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.Library]:
        """Latest library"""
        return await self._call_operation('GET', '/datasets/library/latest', {'county': county, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.Library], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_low_income(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeLowIncomeData:
        """Describe low income"""
        return await self._call_operation('GET', '/datasets/low_income', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeLowIncomeData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_low_income(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.LowIncome]:
        """Latest low income"""
        return await self._call_operation('GET', '/datasets/low_income/latest', {'format': format, 'If-None-Match': if_none_match}, parameters=(('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.LowIncome], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_ltc_facility(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeLtcFacilityData:
        """Describe ltc facility"""
        return await self._call_operation('GET', '/datasets/ltc_facility', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeLtcFacilityData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_ltc_facility(self, *, county: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.LtcFacility]:
        """Latest ltc facility"""
        return await self._call_operation('GET', '/datasets/ltc_facility/latest', {'county': county, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.LtcFacility], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_marine_obs(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeMarineObsData:
        """Describe marine obs"""
        return await self._call_operation('GET', '/datasets/marine_obs', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeMarineObsData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def history_marine_obs(self, *, county: str | _Missing=MISSING, site: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.MarineObs]:
        """History marine obs"""
        return await self._call_operation('GET', '/datasets/marine_obs/history', {'county': county, 'site': site, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('site', 'query', False), ('from', 'query', False), ('to', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.MarineObs], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_marine_obs(self, *, county: str | _Missing=MISSING, site: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.MarineObs]:
        """Latest marine obs"""
        return await self._call_operation('GET', '/datasets/marine_obs/latest', {'county': county, 'site': site, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('site', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.MarineObs], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def sites_marine_obs(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.MarineObsSite]:
        """Sites marine obs"""
        return await self._call_operation('GET', '/datasets/marine_obs/sites', {'county': county, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.MarineObsSite], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_market_daily(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeMarketDailyData:
        """Describe market daily"""
        return await self._call_operation('GET', '/datasets/market_daily', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeMarketDailyData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_market_daily(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.MarketDaily]:
        """Latest market daily"""
        return await self._call_operation('GET', '/datasets/market_daily/latest', {'format': format, 'If-None-Match': if_none_match}, parameters=(('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.MarketDaily], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_medical_facility(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeMedicalFacilityData:
        """Describe medical facility"""
        return await self._call_operation('GET', '/datasets/medical_facility', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeMedicalFacilityData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_medical_facility(self, *, county: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.MedicalFacility]:
        """Latest medical facility"""
        return await self._call_operation('GET', '/datasets/medical_facility/latest', {'county': county, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.MedicalFacility], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_nhi_indicator(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeNhiIndicatorData:
        """Describe nhi indicator"""
        return await self._call_operation('GET', '/datasets/nhi_indicator', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeNhiIndicatorData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_nhi_indicator(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.NhiIndicator]:
        """Latest nhi indicator"""
        return await self._call_operation('GET', '/datasets/nhi_indicator/latest', {'county': county, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.NhiIndicator], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_nhi_visit(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeNhiVisitData:
        """Describe nhi visit"""
        return await self._call_operation('GET', '/datasets/nhi_visit', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeNhiVisitData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def history_nhi_visit(self, *, county: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.NhiVisit]:
        """History nhi visit"""
        return await self._call_operation('GET', '/datasets/nhi_visit/history', {'county': county, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('from', 'query', False), ('to', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.NhiVisit], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_nhi_visit(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.NhiVisit]:
        """Latest nhi visit"""
        return await self._call_operation('GET', '/datasets/nhi_visit/latest', {'county': county, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.NhiVisit], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_occ_injury(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeOccInjuryData:
        """Describe occ injury"""
        return await self._call_operation('GET', '/datasets/occ_injury', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeOccInjuryData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_occ_injury(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.OccInjury]:
        """Latest occ injury"""
        return await self._call_operation('GET', '/datasets/occ_injury/latest', {'county': county, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.OccInjury], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_parental_leave(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeParentalLeaveData:
        """Describe parental leave"""
        return await self._call_operation('GET', '/datasets/parental_leave', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeParentalLeaveData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_parental_leave(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.ParentalLeave]:
        """Latest parental leave"""
        return await self._call_operation('GET', '/datasets/parental_leave/latest', {'format': format, 'If-None-Match': if_none_match}, parameters=(('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.ParentalLeave], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_population_year(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribePopulationYearData:
        """Describe population year"""
        return await self._call_operation('GET', '/datasets/population_year', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribePopulationYearData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def history_population_year(self, *, county: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.PopulationYear]:
        """History population year"""
        return await self._call_operation('GET', '/datasets/population_year/history', {'county': county, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('from', 'query', False), ('to', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.PopulationYear], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_population_year(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.PopulationYear]:
        """Latest population year"""
        return await self._call_operation('GET', '/datasets/population_year/latest', {'county': county, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.PopulationYear], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_poultry_price(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribePoultryPriceData:
        """Describe poultry price"""
        return await self._call_operation('GET', '/datasets/poultry_price', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribePoultryPriceData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def history_poultry_price(self, *, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.PoultryPrice]:
        """History poultry price"""
        return await self._call_operation('GET', '/datasets/poultry_price/history', {'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('from', 'query', False), ('to', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.PoultryPrice], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_poultry_price(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.PoultryPrice]:
        """Latest poultry price"""
        return await self._call_operation('GET', '/datasets/poultry_price/latest', {'format': format, 'If-None-Match': if_none_match}, parameters=(('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.PoultryPrice], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_power_gen(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribePowerGenData:
        """Describe power gen"""
        return await self._call_operation('GET', '/datasets/power_gen', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribePowerGenData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def history_power_gen(self, *, county: str | _Missing=MISSING, site: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.PowerGen]:
        """History power gen"""
        return await self._call_operation('GET', '/datasets/power_gen/history', {'county': county, 'site': site, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('site', 'query', False), ('from', 'query', False), ('to', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.PowerGen], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_power_gen(self, *, county: str | _Missing=MISSING, site: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.PowerGen]:
        """Latest power gen"""
        return await self._call_operation('GET', '/datasets/power_gen/latest', {'county': county, 'site': site, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('site', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.PowerGen], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def sites_power_gen(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.PowerGenSite]:
        """Sites power gen"""
        return await self._call_operation('GET', '/datasets/power_gen/sites', {'county': county, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.PowerGenSite], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_power_load(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribePowerLoadData:
        """Describe power load"""
        return await self._call_operation('GET', '/datasets/power_load', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribePowerLoadData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def history_power_load(self, *, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.PowerLoad]:
        """History power load"""
        return await self._call_operation('GET', '/datasets/power_load/history', {'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('from', 'query', False), ('to', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.PowerLoad], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_power_load(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.PowerLoad]:
        """Latest power load"""
        return await self._call_operation('GET', '/datasets/power_load/latest', {'format': format, 'If-None-Match': if_none_match}, parameters=(('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.PowerLoad], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_power_outage(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribePowerOutageData:
        """Describe power outage"""
        return await self._call_operation('GET', '/datasets/power_outage', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribePowerOutageData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def history_power_outage(self, *, county: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.PowerOutage]:
        """History power outage"""
        return await self._call_operation('GET', '/datasets/power_outage/history', {'county': county, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('from', 'query', False), ('to', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.PowerOutage], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_power_outage(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.PowerOutage]:
        """Latest power outage"""
        return await self._call_operation('GET', '/datasets/power_outage/latest', {'county': county, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.PowerOutage], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_power_peak_daily(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribePowerPeakDailyData:
        """Describe power peak daily"""
        return await self._call_operation('GET', '/datasets/power_peak_daily', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribePowerPeakDailyData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def history_power_peak_daily(self, *, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.PowerPeakDaily]:
        """History power peak daily"""
        return await self._call_operation('GET', '/datasets/power_peak_daily/history', {'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('from', 'query', False), ('to', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.PowerPeakDaily], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_power_peak_daily(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.PowerPeakDaily]:
        """Latest power peak daily"""
        return await self._call_operation('GET', '/datasets/power_peak_daily/latest', {'format': format, 'If-None-Match': if_none_match}, parameters=(('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.PowerPeakDaily], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_power_region(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribePowerRegionData:
        """Describe power region"""
        return await self._call_operation('GET', '/datasets/power_region', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribePowerRegionData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def history_power_region(self, *, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.PowerRegion]:
        """History power region"""
        return await self._call_operation('GET', '/datasets/power_region/history', {'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('from', 'query', False), ('to', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.PowerRegion], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_power_region(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.PowerRegion]:
        """Latest power region"""
        return await self._call_operation('GET', '/datasets/power_region/latest', {'format': format, 'If-None-Match': if_none_match}, parameters=(('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.PowerRegion], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_power_sales(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribePowerSalesData:
        """Describe power sales"""
        return await self._call_operation('GET', '/datasets/power_sales', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribePowerSalesData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def history_power_sales(self, *, county: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.PowerSales]:
        """History power sales"""
        return await self._call_operation('GET', '/datasets/power_sales/history', {'county': county, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('from', 'query', False), ('to', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.PowerSales], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_power_sales(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.PowerSales]:
        """Latest power sales"""
        return await self._call_operation('GET', '/datasets/power_sales/latest', {'county': county, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.PowerSales], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_power_supply_daily(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribePowerSupplyDailyData:
        """Describe power supply daily"""
        return await self._call_operation('GET', '/datasets/power_supply_daily', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribePowerSupplyDailyData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def history_power_supply_daily(self, *, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.PowerSupplyDaily]:
        """History power supply daily"""
        return await self._call_operation('GET', '/datasets/power_supply_daily/history', {'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('from', 'query', False), ('to', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.PowerSupplyDaily], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_power_supply_daily(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.PowerSupplyDaily]:
        """Latest power supply daily"""
        return await self._call_operation('GET', '/datasets/power_supply_daily/latest', {'format': format, 'If-None-Match': if_none_match}, parameters=(('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.PowerSupplyDaily], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_power_supply_forecast(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribePowerSupplyForecastData:
        """Describe power supply forecast"""
        return await self._call_operation('GET', '/datasets/power_supply_forecast', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribePowerSupplyForecastData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def history_power_supply_forecast(self, *, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.PowerSupplyForecast]:
        """History power supply forecast"""
        return await self._call_operation('GET', '/datasets/power_supply_forecast/history', {'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('from', 'query', False), ('to', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.PowerSupplyForecast], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_power_supply_forecast(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.PowerSupplyForecast]:
        """Latest power supply forecast"""
        return await self._call_operation('GET', '/datasets/power_supply_forecast/latest', {'format': format, 'If-None-Match': if_none_match}, parameters=(('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.PowerSupplyForecast], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_protection_case(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeProtectionCaseData:
        """Describe protection case"""
        return await self._call_operation('GET', '/datasets/protection_case', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeProtectionCaseData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_protection_case(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.ProtectionCase]:
        """Latest protection case"""
        return await self._call_operation('GET', '/datasets/protection_case/latest', {'county': county, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.ProtectionCase], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_public_toilet(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribePublicToiletData:
        """Describe public toilet"""
        return await self._call_operation('GET', '/datasets/public_toilet', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribePublicToiletData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_public_toilet(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.PublicToilet]:
        """Latest public toilet"""
        return await self._call_operation('GET', '/datasets/public_toilet/latest', {'county': county, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.PublicToilet], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_radar_image(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeRadarImageData:
        """Describe radar image"""
        return await self._call_operation('GET', '/datasets/radar_image', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeRadarImageData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def history_radar_image(self, *, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.RadarImage]:
        """History radar image"""
        return await self._call_operation('GET', '/datasets/radar_image/history', {'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('from', 'query', False), ('to', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.RadarImage], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_radar_image(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.RadarImage]:
        """Latest radar image"""
        return await self._call_operation('GET', '/datasets/radar_image/latest', {'format': format, 'If-None-Match': if_none_match}, parameters=(('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.RadarImage], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_radar_layer(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeRadarLayerData:
        """Describe radar layer"""
        return await self._call_operation('GET', '/datasets/radar_layer', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeRadarLayerData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def history_radar_layer(self, *, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.RadarLayer]:
        """History radar layer"""
        return await self._call_operation('GET', '/datasets/radar_layer/history', {'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('from', 'query', False), ('to', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.RadarLayer], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_radar_layer(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.RadarLayer]:
        """Latest radar layer"""
        return await self._call_operation('GET', '/datasets/radar_layer/latest', {'format': format, 'If-None-Match': if_none_match}, parameters=(('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.RadarLayer], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_rail_alert(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeRailAlertData:
        """Describe rail alert"""
        return await self._call_operation('GET', '/datasets/rail_alert', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeRailAlertData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def history_rail_alert(self, *, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.RailAlert]:
        """History rail alert"""
        return await self._call_operation('GET', '/datasets/rail_alert/history', {'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('from', 'query', False), ('to', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.RailAlert], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_rail_alert(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.RailAlert]:
        """Latest rail alert"""
        return await self._call_operation('GET', '/datasets/rail_alert/latest', {'format': format, 'If-None-Match': if_none_match}, parameters=(('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.RailAlert], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_rain_obs(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeRainObsData:
        """Describe rain obs"""
        return await self._call_operation('GET', '/datasets/rain_obs', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeRainObsData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def history_rain_obs(self, *, county: str | _Missing=MISSING, site: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.RainObs]:
        """History rain obs"""
        return await self._call_operation('GET', '/datasets/rain_obs/history', {'county': county, 'site': site, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('site', 'query', False), ('from', 'query', False), ('to', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.RainObs], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_rain_obs(self, *, county: str | _Missing=MISSING, site: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.RainObs]:
        """Latest rain obs"""
        return await self._call_operation('GET', '/datasets/rain_obs/latest', {'county': county, 'site': site, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('site', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.RainObs], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def sites_rain_obs(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.RainObsSite]:
        """Sites rain obs"""
        return await self._call_operation('GET', '/datasets/rain_obs/sites', {'county': county, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.RainObsSite], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_real_estate(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeRealEstateData:
        """Describe real estate"""
        return await self._call_operation('GET', '/datasets/real_estate', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeRealEstateData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def history_real_estate(self, *, county: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.RealEstate]:
        """History real estate"""
        return await self._call_operation('GET', '/datasets/real_estate/history', {'county': county, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('from', 'query', False), ('to', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.RealEstate], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_real_estate(self, *, county: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.RealEstate]:
        """Latest real estate"""
        return await self._call_operation('GET', '/datasets/real_estate/latest', {'county': county, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.RealEstate], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_referendum(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeReferendumData:
        """Describe referendum"""
        return await self._call_operation('GET', '/datasets/referendum', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeReferendumData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_referendum(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.Referendum]:
        """Latest referendum"""
        return await self._call_operation('GET', '/datasets/referendum/latest', {'format': format, 'If-None-Match': if_none_match}, parameters=(('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.Referendum], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_renewable_month(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeRenewableMonthData:
        """Describe renewable month"""
        return await self._call_operation('GET', '/datasets/renewable_month', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeRenewableMonthData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def history_renewable_month(self, *, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.RenewableMonth]:
        """History renewable month"""
        return await self._call_operation('GET', '/datasets/renewable_month/history', {'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('from', 'query', False), ('to', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.RenewableMonth], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_renewable_month(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.RenewableMonth]:
        """Latest renewable month"""
        return await self._call_operation('GET', '/datasets/renewable_month/latest', {'format': format, 'If-None-Match': if_none_match}, parameters=(('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.RenewableMonth], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_reservoir_obs(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeReservoirObsData:
        """Describe reservoir obs"""
        return await self._call_operation('GET', '/datasets/reservoir_obs', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeReservoirObsData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def history_reservoir_obs(self, *, county: str | _Missing=MISSING, site: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.ReservoirObs]:
        """History reservoir obs"""
        return await self._call_operation('GET', '/datasets/reservoir_obs/history', {'county': county, 'site': site, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('site', 'query', False), ('from', 'query', False), ('to', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.ReservoirObs], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_reservoir_obs(self, *, county: str | _Missing=MISSING, site: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.ReservoirObs]:
        """Latest reservoir obs"""
        return await self._call_operation('GET', '/datasets/reservoir_obs/latest', {'county': county, 'site': site, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('site', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.ReservoirObs], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def sites_reservoir_obs(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.ReservoirObsSite]:
        """Sites reservoir obs"""
        return await self._call_operation('GET', '/datasets/reservoir_obs/sites', {'county': county, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.ReservoirObsSite], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_river_level(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeRiverLevelData:
        """Describe river level"""
        return await self._call_operation('GET', '/datasets/river_level', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeRiverLevelData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def history_river_level(self, *, county: str | _Missing=MISSING, site: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.RiverLevel]:
        """History river level"""
        return await self._call_operation('GET', '/datasets/river_level/history', {'county': county, 'site': site, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('site', 'query', False), ('from', 'query', False), ('to', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.RiverLevel], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_river_level(self, *, county: str | _Missing=MISSING, site: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.RiverLevel]:
        """Latest river level"""
        return await self._call_operation('GET', '/datasets/river_level/latest', {'county': county, 'site': site, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('site', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.RiverLevel], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def sites_river_level(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.RiverLevelSite]:
        """Sites river level"""
        return await self._call_operation('GET', '/datasets/river_level/sites', {'county': county, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.RiverLevelSite], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_river_quality(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeRiverQualityData:
        """Describe river quality"""
        return await self._call_operation('GET', '/datasets/river_quality', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeRiverQualityData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def history_river_quality(self, *, county: str | _Missing=MISSING, site: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.RiverQuality]:
        """History river quality"""
        return await self._call_operation('GET', '/datasets/river_quality/history', {'county': county, 'site': site, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('site', 'query', False), ('from', 'query', False), ('to', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.RiverQuality], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_river_quality(self, *, county: str | _Missing=MISSING, site: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.RiverQuality]:
        """Latest river quality"""
        return await self._call_operation('GET', '/datasets/river_quality/latest', {'county': county, 'site': site, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('site', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.RiverQuality], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def sites_river_quality(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.RiverQualitySite]:
        """Sites river quality"""
        return await self._call_operation('GET', '/datasets/river_quality/sites', {'county': county, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.RiverQualitySite], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_satellite_image(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeSatelliteImageData:
        """Describe satellite image"""
        return await self._call_operation('GET', '/datasets/satellite_image', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeSatelliteImageData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def history_satellite_image(self, *, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.SatelliteImage]:
        """History satellite image"""
        return await self._call_operation('GET', '/datasets/satellite_image/history', {'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('from', 'query', False), ('to', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.SatelliteImage], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_satellite_image(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.SatelliteImage]:
        """Latest satellite image"""
        return await self._call_operation('GET', '/datasets/satellite_image/latest', {'format': format, 'If-None-Match': if_none_match}, parameters=(('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.SatelliteImage], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_school(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeSchoolData:
        """Describe school"""
        return await self._call_operation('GET', '/datasets/school', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeSchoolData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_school(self, *, county: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.School]:
        """Latest school"""
        return await self._call_operation('GET', '/datasets/school/latest', {'county': county, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.School], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_school_students(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeSchoolStudentsData:
        """Describe school students"""
        return await self._call_operation('GET', '/datasets/school_students', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeSchoolStudentsData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def history_school_students(self, *, county: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.SchoolStudents]:
        """History school students"""
        return await self._call_operation('GET', '/datasets/school_students/history', {'county': county, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('from', 'query', False), ('to', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.SchoolStudents], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_school_students(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.SchoolStudents]:
        """Latest school students"""
        return await self._call_operation('GET', '/datasets/school_students/latest', {'county': county, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.SchoolStudents], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_self_pay_item(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeSelfPayItemData:
        """Describe self pay item"""
        return await self._call_operation('GET', '/datasets/self_pay_item', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeSelfPayItemData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_self_pay_item(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.SelfPayItem]:
        """Latest self pay item"""
        return await self._call_operation('GET', '/datasets/self_pay_item/latest', {'county': county, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.SelfPayItem], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_shelter(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeShelterData:
        """Describe shelter"""
        return await self._call_operation('GET', '/datasets/shelter', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeShelterData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_shelter(self, *, county: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.Shelter]:
        """Latest shelter"""
        return await self._call_operation('GET', '/datasets/shelter/latest', {'county': county, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.Shelter], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_shelter_animal(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeShelterAnimalData:
        """Describe shelter animal"""
        return await self._call_operation('GET', '/datasets/shelter_animal', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeShelterAnimalData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_shelter_animal(self, *, county: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.ShelterAnimal]:
        """Latest shelter animal"""
        return await self._call_operation('GET', '/datasets/shelter_animal/latest', {'county': county, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.ShelterAnimal], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_shelter_report(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeShelterReportData:
        """Describe shelter report"""
        return await self._call_operation('GET', '/datasets/shelter_report', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeShelterReportData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def history_shelter_report(self, *, county: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.ShelterReport]:
        """History shelter report"""
        return await self._call_operation('GET', '/datasets/shelter_report/history', {'county': county, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('from', 'query', False), ('to', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.ShelterReport], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_shelter_report(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.ShelterReport]:
        """Latest shelter report"""
        return await self._call_operation('GET', '/datasets/shelter_report/latest', {'county': county, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.ShelterReport], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_shelter_stats(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeShelterStatsData:
        """Describe shelter stats"""
        return await self._call_operation('GET', '/datasets/shelter_stats', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeShelterStatsData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def history_shelter_stats(self, *, county: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.ShelterStats]:
        """History shelter stats"""
        return await self._call_operation('GET', '/datasets/shelter_stats/history', {'county': county, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('from', 'query', False), ('to', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.ShelterStats], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_shelter_stats(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.ShelterStats]:
        """Latest shelter stats"""
        return await self._call_operation('GET', '/datasets/shelter_stats/latest', {'county': county, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.ShelterStats], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_sports_venue(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeSportsVenueData:
        """Describe sports venue"""
        return await self._call_operation('GET', '/datasets/sports_venue', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeSportsVenueData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_sports_venue(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.SportsVenue]:
        """Latest sports venue"""
        return await self._call_operation('GET', '/datasets/sports_venue/latest', {'county': county, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.SportsVenue], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_sun_moon(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeSunMoonData:
        """Describe sun moon"""
        return await self._call_operation('GET', '/datasets/sun_moon', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeSunMoonData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def history_sun_moon(self, *, county: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.SunMoon]:
        """History sun moon"""
        return await self._call_operation('GET', '/datasets/sun_moon/history', {'county': county, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('from', 'query', False), ('to', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.SunMoon], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_sun_moon(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.SunMoon]:
        """Latest sun moon"""
        return await self._call_operation('GET', '/datasets/sun_moon/latest', {'county': county, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.SunMoon], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_tax_revenue(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeTaxRevenueData:
        """Describe tax revenue"""
        return await self._call_operation('GET', '/datasets/tax_revenue', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeTaxRevenueData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_tax_revenue(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.TaxRevenue]:
        """Latest tax revenue"""
        return await self._call_operation('GET', '/datasets/tax_revenue/latest', {'format': format, 'If-None-Match': if_none_match}, parameters=(('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.TaxRevenue], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_tide_forecast(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeTideForecastData:
        """Describe tide forecast"""
        return await self._call_operation('GET', '/datasets/tide_forecast', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeTideForecastData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_tide_forecast(self, *, county: str | _Missing=MISSING, site: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.TideForecastNow]:
        """Latest tide forecast"""
        return await self._call_operation('GET', '/datasets/tide_forecast/latest', {'county': county, 'site': site, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('site', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.TideForecastNow], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def sites_tide_forecast(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.TideForecastSite]:
        """Sites tide forecast"""
        return await self._call_operation('GET', '/datasets/tide_forecast/sites', {'county': county, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.TideForecastSite], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_tourism_attraction(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeTourismAttractionData:
        """Describe tourism attraction"""
        return await self._call_operation('GET', '/datasets/tourism_attraction', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeTourismAttractionData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_tourism_attraction(self, *, county: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.TourismAttraction]:
        """Latest tourism attraction"""
        return await self._call_operation('GET', '/datasets/tourism_attraction/latest', {'county': county, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.TourismAttraction], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_tourism_hotel(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeTourismHotelData:
        """Describe tourism hotel"""
        return await self._call_operation('GET', '/datasets/tourism_hotel', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeTourismHotelData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_tourism_hotel(self, *, county: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.TourismHotel]:
        """Latest tourism hotel"""
        return await self._call_operation('GET', '/datasets/tourism_hotel/latest', {'county': county, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.TourismHotel], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_town_forecast(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeTownForecastData:
        """Describe town forecast"""
        return await self._call_operation('GET', '/datasets/town_forecast', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeTownForecastData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_town_forecast(self, *, county: str | _Missing=MISSING, site: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.TownForecastNow]:
        """Latest town forecast"""
        return await self._call_operation('GET', '/datasets/town_forecast/latest', {'county': county, 'site': site, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('site', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.TownForecastNow], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def sites_town_forecast(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.TownForecastSite]:
        """Sites town forecast"""
        return await self._call_operation('GET', '/datasets/town_forecast/sites', {'county': county, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.TownForecastSite], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_town_forecast_week(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeTownForecastWeekData:
        """Describe town forecast week"""
        return await self._call_operation('GET', '/datasets/town_forecast_week', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeTownForecastWeekData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_town_forecast_week(self, *, county: str | _Missing=MISSING, site: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.TownForecastWeekNow]:
        """Latest town forecast week"""
        return await self._call_operation('GET', '/datasets/town_forecast_week/latest', {'county': county, 'site': site, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('site', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.TownForecastWeekNow], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def sites_town_forecast_week(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.TownForecastWeekSite]:
        """Sites town forecast week"""
        return await self._call_operation('GET', '/datasets/town_forecast_week/sites', {'county': county, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.TownForecastWeekSite], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_tra_live(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeTraLiveData:
        """Describe tra live"""
        return await self._call_operation('GET', '/datasets/tra_live', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeTraLiveData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def history_tra_live(self, *, site: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.TraLive]:
        """History tra live"""
        return await self._call_operation('GET', '/datasets/tra_live/history', {'site': site, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('site', 'query', False), ('from', 'query', False), ('to', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.TraLive], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_tra_live(self, *, site: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.TraLiveNow]:
        """Latest tra live"""
        return await self._call_operation('GET', '/datasets/tra_live/latest', {'site': site, 'format': format, 'If-None-Match': if_none_match}, parameters=(('site', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.TraLiveNow], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def sites_tra_live(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.TraLiveSite]:
        """Sites tra live"""
        return await self._call_operation('GET', '/datasets/tra_live/sites', {'format': format, 'If-None-Match': if_none_match}, parameters=(('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.TraLiveSite], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_trade(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeTradeData:
        """Describe trade"""
        return await self._call_operation('GET', '/datasets/trade', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeTradeData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_trade(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.Trade]:
        """Latest trade"""
        return await self._call_operation('GET', '/datasets/trade/latest', {'format': format, 'If-None-Match': if_none_match}, parameters=(('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.Trade], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_traffic_accident(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeTrafficAccidentData:
        """Describe traffic accident"""
        return await self._call_operation('GET', '/datasets/traffic_accident', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeTrafficAccidentData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def history_traffic_accident(self, *, county: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.TrafficAccident]:
        """History traffic accident"""
        return await self._call_operation('GET', '/datasets/traffic_accident/history', {'county': county, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('from', 'query', False), ('to', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.TrafficAccident], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_traffic_accident(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.TrafficAccident]:
        """Latest traffic accident"""
        return await self._call_operation('GET', '/datasets/traffic_accident/latest', {'county': county, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.TrafficAccident], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_tsunami(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeTsunamiData:
        """Describe tsunami"""
        return await self._call_operation('GET', '/datasets/tsunami', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeTsunamiData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def history_tsunami(self, *, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.Tsunami]:
        """History tsunami"""
        return await self._call_operation('GET', '/datasets/tsunami/history', {'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('from', 'query', False), ('to', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.Tsunami], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_tsunami(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.Tsunami]:
        """Latest tsunami"""
        return await self._call_operation('GET', '/datasets/tsunami/latest', {'format': format, 'If-None-Match': if_none_match}, parameters=(('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.Tsunami], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_typhoon_track(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeTyphoonTrackData:
        """Describe typhoon track"""
        return await self._call_operation('GET', '/datasets/typhoon_track', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeTyphoonTrackData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def history_typhoon_track(self, *, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.TyphoonTrack]:
        """History typhoon track"""
        return await self._call_operation('GET', '/datasets/typhoon_track/history', {'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('from', 'query', False), ('to', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.TyphoonTrack], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_typhoon_track(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.TyphoonTrack]:
        """Latest typhoon track"""
        return await self._call_operation('GET', '/datasets/typhoon_track/latest', {'format': format, 'If-None-Match': if_none_match}, parameters=(('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.TyphoonTrack], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_typhoon_warning(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeTyphoonWarningData:
        """Describe typhoon warning"""
        return await self._call_operation('GET', '/datasets/typhoon_warning', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeTyphoonWarningData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def history_typhoon_warning(self, *, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.TyphoonWarning]:
        """History typhoon warning"""
        return await self._call_operation('GET', '/datasets/typhoon_warning/history', {'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('from', 'query', False), ('to', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.TyphoonWarning], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_typhoon_warning(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.TyphoonWarning]:
        """Latest typhoon warning"""
        return await self._call_operation('GET', '/datasets/typhoon_warning/latest', {'format': format, 'If-None-Match': if_none_match}, parameters=(('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.TyphoonWarning], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_unemp_county(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeUnempCountyData:
        """Describe unemp county"""
        return await self._call_operation('GET', '/datasets/unemp_county', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeUnempCountyData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_unemp_county(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.UnempCounty]:
        """Latest unemp county"""
        return await self._call_operation('GET', '/datasets/unemp_county/latest', {'format': format, 'If-None-Match': if_none_match}, parameters=(('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.UnempCounty], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_uv_obs(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeUvObsData:
        """Describe uv obs"""
        return await self._call_operation('GET', '/datasets/uv_obs', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeUvObsData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def history_uv_obs(self, *, county: str | _Missing=MISSING, site: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.UvObs]:
        """History uv obs"""
        return await self._call_operation('GET', '/datasets/uv_obs/history', {'county': county, 'site': site, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('site', 'query', False), ('from', 'query', False), ('to', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.UvObs], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_uv_obs(self, *, county: str | _Missing=MISSING, site: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.UvObs]:
        """Latest uv obs"""
        return await self._call_operation('GET', '/datasets/uv_obs/latest', {'county': county, 'site': site, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('site', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.UvObs], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def sites_uv_obs(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.UvObsSite]:
        """Sites uv obs"""
        return await self._call_operation('GET', '/datasets/uv_obs/sites', {'county': county, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.UvObsSite], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_visitor_arrival(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeVisitorArrivalData:
        """Describe visitor arrival"""
        return await self._call_operation('GET', '/datasets/visitor_arrival', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeVisitorArrivalData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_visitor_arrival(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.VisitorArrival]:
        """Latest visitor arrival"""
        return await self._call_operation('GET', '/datasets/visitor_arrival/latest', {'format': format, 'If-None-Match': if_none_match}, parameters=(('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.VisitorArrival], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_vital_month(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeVitalMonthData:
        """Describe vital month"""
        return await self._call_operation('GET', '/datasets/vital_month', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeVitalMonthData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def history_vital_month(self, *, county: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.VitalMonth]:
        """History vital month"""
        return await self._call_operation('GET', '/datasets/vital_month/history', {'county': county, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('from', 'query', False), ('to', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.VitalMonth], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_vital_month(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.VitalMonth]:
        """Latest vital month"""
        return await self._call_operation('GET', '/datasets/vital_month/latest', {'county': county, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.VitalMonth], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_wage_month(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeWageMonthData:
        """Describe wage month"""
        return await self._call_operation('GET', '/datasets/wage_month', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeWageMonthData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_wage_month(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.WageMonth]:
        """Latest wage month"""
        return await self._call_operation('GET', '/datasets/wage_month/latest', {'format': format, 'If-None-Match': if_none_match}, parameters=(('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.WageMonth], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_waste(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeWasteData:
        """Describe waste"""
        return await self._call_operation('GET', '/datasets/waste', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeWasteData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def history_waste(self, *, county: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.Waste]:
        """History waste"""
        return await self._call_operation('GET', '/datasets/waste/history', {'county': county, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('from', 'query', False), ('to', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.Waste], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_waste(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.Waste]:
        """Latest waste"""
        return await self._call_operation('GET', '/datasets/waste/latest', {'county': county, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.Waste], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_water_outage(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeWaterOutageData:
        """Describe water outage"""
        return await self._call_operation('GET', '/datasets/water_outage', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeWaterOutageData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def history_water_outage(self, *, county: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.WaterOutage]:
        """History water outage"""
        return await self._call_operation('GET', '/datasets/water_outage/history', {'county': county, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('from', 'query', False), ('to', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.WaterOutage], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_water_outage(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.WaterOutage]:
        """Latest water outage"""
        return await self._call_operation('GET', '/datasets/water_outage/latest', {'county': county, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.WaterOutage], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_water_outage_taipei(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeWaterOutageTaipeiData:
        """Describe water outage taipei"""
        return await self._call_operation('GET', '/datasets/water_outage_taipei', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeWaterOutageTaipeiData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def history_water_outage_taipei(self, *, county: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.WaterOutageTaipei]:
        """History water outage taipei"""
        return await self._call_operation('GET', '/datasets/water_outage_taipei/history', {'county': county, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('from', 'query', False), ('to', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.WaterOutageTaipei], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_water_outage_taipei(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.WaterOutageTaipei]:
        """Latest water outage taipei"""
        return await self._call_operation('GET', '/datasets/water_outage_taipei/latest', {'county': county, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.WaterOutageTaipei], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_weather_advisory(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeWeatherAdvisoryData:
        """Describe weather advisory"""
        return await self._call_operation('GET', '/datasets/weather_advisory', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeWeatherAdvisoryData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def history_weather_advisory(self, *, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.WeatherAdvisory]:
        """History weather advisory"""
        return await self._call_operation('GET', '/datasets/weather_advisory/history', {'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('from', 'query', False), ('to', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.WeatherAdvisory], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_weather_advisory(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.WeatherAdvisory]:
        """Latest weather advisory"""
        return await self._call_operation('GET', '/datasets/weather_advisory/latest', {'format': format, 'If-None-Match': if_none_match}, parameters=(('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.WeatherAdvisory], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_weather_obs(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeWeatherObsData:
        """Describe weather obs"""
        return await self._call_operation('GET', '/datasets/weather_obs', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeWeatherObsData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def history_weather_obs(self, *, county: str | _Missing=MISSING, site: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.WeatherObs]:
        """History weather obs"""
        return await self._call_operation('GET', '/datasets/weather_obs/history', {'county': county, 'site': site, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('site', 'query', False), ('from', 'query', False), ('to', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.WeatherObs], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_weather_obs(self, *, county: str | _Missing=MISSING, site: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.WeatherObs]:
        """Latest weather obs"""
        return await self._call_operation('GET', '/datasets/weather_obs/latest', {'county': county, 'site': site, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('site', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.WeatherObs], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def sites_weather_obs(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.WeatherObsSite]:
        """Sites weather obs"""
        return await self._call_operation('GET', '/datasets/weather_obs/sites', {'county': county, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.WeatherObsSite], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_weather_warning(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeWeatherWarningData:
        """Describe weather warning"""
        return await self._call_operation('GET', '/datasets/weather_warning', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeWeatherWarningData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def history_weather_warning(self, *, county: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.WeatherWarning]:
        """History weather warning"""
        return await self._call_operation('GET', '/datasets/weather_warning/history', {'county': county, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('from', 'query', False), ('to', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.WeatherWarning], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_weather_warning(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.WeatherWarning]:
        """Latest weather warning"""
        return await self._call_operation('GET', '/datasets/weather_warning/latest', {'county': county, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.WeatherWarning], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_welfare_facility(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeWelfareFacilityData:
        """Describe welfare facility"""
        return await self._call_operation('GET', '/datasets/welfare_facility', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeWelfareFacilityData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_welfare_facility(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.WelfareFacility]:
        """Latest welfare facility"""
        return await self._call_operation('GET', '/datasets/welfare_facility/latest', {'county': county, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.WelfareFacility], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_wind_layer(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeWindLayerData:
        """Describe wind layer"""
        return await self._call_operation('GET', '/datasets/wind_layer', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeWindLayerData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def history_wind_layer(self, *, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.WindLayer]:
        """History wind layer"""
        return await self._call_operation('GET', '/datasets/wind_layer/history', {'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('from', 'query', False), ('to', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.WindLayer], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_wind_layer(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.WindLayer]:
        """Latest wind layer"""
        return await self._call_operation('GET', '/datasets/wind_layer/latest', {'format': format, 'If-None-Match': if_none_match}, parameters=(('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.WindLayer], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def describe_work_closure(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DescribeWorkClosureData:
        """Describe work closure"""
        return await self._call_operation('GET', '/datasets/work_closure', {'If-None-Match': if_none_match}, parameters=(('If-None-Match', 'header', False),), response_type=models.DescribeWorkClosureData, meta_type=models.Empty, body=MISSING, detailed=detailed, force=force, **request_options)

    async def history_work_closure(self, *, county: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.WorkClosure]:
        """History work closure"""
        return await self._call_operation('GET', '/datasets/work_closure/history', {'county': county, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('from', 'query', False), ('to', 'query', False), ('cursor', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.WorkClosure], meta_type=models.HistoryMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def latest_work_closure(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, force: bool = False, **request_options: Any) -> list[models.WorkClosure]:
        """Latest work closure"""
        return await self._call_operation('GET', '/datasets/work_closure/latest', {'county': county, 'format': format, 'If-None-Match': if_none_match}, parameters=(('county', 'query', False), ('format', 'query', False), ('If-None-Match', 'header', False)), response_type=list[models.WorkClosure], meta_type=models.TableMeta, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_index_aqi_forecast(self, *, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DownloadIndex:
        """Download index aqi forecast"""
        return await self._call_operation('GET', '/downloads/aqi_forecast/index.json', {}, response_type=models.DownloadIndex, origin=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_aqi_forecast(self, *, month: str, detailed: bool = False, force: bool = False, **request_options: Any) -> Any:
        """Download aqi forecast"""
        return await self._call_operation('GET', '/downloads/aqi_forecast/{month}.csv.gz', {'month': month}, parameters=(('month', 'path', True),), origin=True, binary=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_index_aqi_obs(self, *, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DownloadIndex:
        """Download index aqi obs"""
        return await self._call_operation('GET', '/downloads/aqi_obs/index.json', {}, response_type=models.DownloadIndex, origin=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_aqi_obs(self, *, month: str, detailed: bool = False, force: bool = False, **request_options: Any) -> Any:
        """Download aqi obs"""
        return await self._call_operation('GET', '/downloads/aqi_obs/{month}.csv.gz', {'month': month}, parameters=(('month', 'path', True),), origin=True, binary=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_index_bike_availability(self, *, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DownloadIndex:
        """Download index bike availability"""
        return await self._call_operation('GET', '/downloads/bike_availability/index.json', {}, response_type=models.DownloadIndex, origin=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_bike_availability(self, *, month: str, detailed: bool = False, force: bool = False, **request_options: Any) -> Any:
        """Download bike availability"""
        return await self._call_operation('GET', '/downloads/bike_availability/{month}.csv.gz', {'month': month}, parameters=(('month', 'path', True),), origin=True, binary=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_index_climate(self, *, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DownloadIndex:
        """Download index climate"""
        return await self._call_operation('GET', '/downloads/climate/index.json', {}, response_type=models.DownloadIndex, origin=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_climate(self, *, month: str, detailed: bool = False, force: bool = False, **request_options: Any) -> Any:
        """Download climate"""
        return await self._call_operation('GET', '/downloads/climate/{month}.csv.gz', {'month': month}, parameters=(('month', 'path', True),), origin=True, binary=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_index_county_forecast(self, *, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DownloadIndex:
        """Download index county forecast"""
        return await self._call_operation('GET', '/downloads/county_forecast/index.json', {}, response_type=models.DownloadIndex, origin=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_county_forecast(self, *, month: str, detailed: bool = False, force: bool = False, **request_options: Any) -> Any:
        """Download county forecast"""
        return await self._call_operation('GET', '/downloads/county_forecast/{month}.csv.gz', {'month': month}, parameters=(('month', 'path', True),), origin=True, binary=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_index_crime_month(self, *, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DownloadIndex:
        """Download index crime month"""
        return await self._call_operation('GET', '/downloads/crime_month/index.json', {}, response_type=models.DownloadIndex, origin=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_crime_month(self, *, month: str, detailed: bool = False, force: bool = False, **request_options: Any) -> Any:
        """Download crime month"""
        return await self._call_operation('GET', '/downloads/crime_month/{month}.csv.gz', {'month': month}, parameters=(('month', 'path', True),), origin=True, binary=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_index_debris_alert(self, *, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DownloadIndex:
        """Download index debris alert"""
        return await self._call_operation('GET', '/downloads/debris_alert/index.json', {}, response_type=models.DownloadIndex, origin=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_debris_alert(self, *, month: str, detailed: bool = False, force: bool = False, **request_options: Any) -> Any:
        """Download debris alert"""
        return await self._call_operation('GET', '/downloads/debris_alert/{month}.csv.gz', {'month': month}, parameters=(('month', 'path', True),), origin=True, binary=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_index_dengue_daily(self, *, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DownloadIndex:
        """Download index dengue daily"""
        return await self._call_operation('GET', '/downloads/dengue_daily/index.json', {}, response_type=models.DownloadIndex, origin=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_dengue_daily(self, *, month: str, detailed: bool = False, force: bool = False, **request_options: Any) -> Any:
        """Download dengue daily"""
        return await self._call_operation('GET', '/downloads/dengue_daily/{month}.csv.gz', {'month': month}, parameters=(('month', 'path', True),), origin=True, binary=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_index_disaster_alert(self, *, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DownloadIndex:
        """Download index disaster alert"""
        return await self._call_operation('GET', '/downloads/disaster_alert/index.json', {}, response_type=models.DownloadIndex, origin=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_disaster_alert(self, *, month: str, detailed: bool = False, force: bool = False, **request_options: Any) -> Any:
        """Download disaster alert"""
        return await self._call_operation('GET', '/downloads/disaster_alert/{month}.csv.gz', {'month': month}, parameters=(('month', 'path', True),), origin=True, binary=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_index_earthquake(self, *, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DownloadIndex:
        """Download index earthquake"""
        return await self._call_operation('GET', '/downloads/earthquake/index.json', {}, response_type=models.DownloadIndex, origin=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_earthquake(self, *, month: str, detailed: bool = False, force: bool = False, **request_options: Any) -> Any:
        """Download earthquake"""
        return await self._call_operation('GET', '/downloads/earthquake/{month}.csv.gz', {'month': month}, parameters=(('month', 'path', True),), origin=True, binary=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_index_earthquake_local(self, *, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DownloadIndex:
        """Download index earthquake local"""
        return await self._call_operation('GET', '/downloads/earthquake_local/index.json', {}, response_type=models.DownloadIndex, origin=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_earthquake_local(self, *, month: str, detailed: bool = False, force: bool = False, **request_options: Any) -> Any:
        """Download earthquake local"""
        return await self._call_operation('GET', '/downloads/earthquake_local/{month}.csv.gz', {'month': month}, parameters=(('month', 'path', True),), origin=True, binary=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_index_econ_indicator(self, *, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DownloadIndex:
        """Download index econ indicator"""
        return await self._call_operation('GET', '/downloads/econ_indicator/index.json', {}, response_type=models.DownloadIndex, origin=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_econ_indicator(self, *, month: str, detailed: bool = False, force: bool = False, **request_options: Any) -> Any:
        """Download econ indicator"""
        return await self._call_operation('GET', '/downloads/econ_indicator/{month}.csv.gz', {'month': month}, parameters=(('month', 'path', True),), origin=True, binary=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_index_ev_live(self, *, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DownloadIndex:
        """Download index ev live"""
        return await self._call_operation('GET', '/downloads/ev_live/index.json', {}, response_type=models.DownloadIndex, origin=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_ev_live(self, *, month: str, detailed: bool = False, force: bool = False, **request_options: Any) -> Any:
        """Download ev live"""
        return await self._call_operation('GET', '/downloads/ev_live/{month}.csv.gz', {'month': month}, parameters=(('month', 'path', True),), origin=True, binary=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_index_farm_price(self, *, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DownloadIndex:
        """Download index farm price"""
        return await self._call_operation('GET', '/downloads/farm_price/index.json', {}, response_type=models.DownloadIndex, origin=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_farm_price(self, *, month: str, detailed: bool = False, force: bool = False, **request_options: Any) -> Any:
        """Download farm price"""
        return await self._call_operation('GET', '/downloads/farm_price/{month}.csv.gz', {'month': month}, parameters=(('month', 'path', True),), origin=True, binary=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_index_fire_incident(self, *, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DownloadIndex:
        """Download index fire incident"""
        return await self._call_operation('GET', '/downloads/fire_incident/index.json', {}, response_type=models.DownloadIndex, origin=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_fire_incident(self, *, month: str, detailed: bool = False, force: bool = False, **request_options: Any) -> Any:
        """Download fire incident"""
        return await self._call_operation('GET', '/downloads/fire_incident/{month}.csv.gz', {'month': month}, parameters=(('month', 'path', True),), origin=True, binary=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_index_flight(self, *, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DownloadIndex:
        """Download index flight"""
        return await self._call_operation('GET', '/downloads/flight/index.json', {}, response_type=models.DownloadIndex, origin=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_flight(self, *, month: str, detailed: bool = False, force: bool = False, **request_options: Any) -> Any:
        """Download flight"""
        return await self._call_operation('GET', '/downloads/flight/{month}.csv.gz', {'month': month}, parameters=(('month', 'path', True),), origin=True, binary=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_index_flood_sensor(self, *, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DownloadIndex:
        """Download index flood sensor"""
        return await self._call_operation('GET', '/downloads/flood_sensor/index.json', {}, response_type=models.DownloadIndex, origin=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_flood_sensor(self, *, month: str, detailed: bool = False, force: bool = False, **request_options: Any) -> Any:
        """Download flood sensor"""
        return await self._call_operation('GET', '/downloads/flood_sensor/{month}.csv.gz', {'month': month}, parameters=(('month', 'path', True),), origin=True, binary=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_index_food_rejection(self, *, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DownloadIndex:
        """Download index food rejection"""
        return await self._call_operation('GET', '/downloads/food_rejection/index.json', {}, response_type=models.DownloadIndex, origin=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_food_rejection(self, *, month: str, detailed: bool = False, force: bool = False, **request_options: Any) -> Any:
        """Download food rejection"""
        return await self._call_operation('GET', '/downloads/food_rejection/{month}.csv.gz', {'month': month}, parameters=(('month', 'path', True),), origin=True, binary=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_index_foreign_resident(self, *, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DownloadIndex:
        """Download index foreign resident"""
        return await self._call_operation('GET', '/downloads/foreign_resident/index.json', {}, response_type=models.DownloadIndex, origin=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_foreign_resident(self, *, month: str, detailed: bool = False, force: bool = False, **request_options: Any) -> Any:
        """Download foreign resident"""
        return await self._call_operation('GET', '/downloads/foreign_resident/{month}.csv.gz', {'month': month}, parameters=(('month', 'path', True),), origin=True, binary=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_index_freeway_traffic(self, *, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DownloadIndex:
        """Download index freeway traffic"""
        return await self._call_operation('GET', '/downloads/freeway_traffic/index.json', {}, response_type=models.DownloadIndex, origin=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_freeway_traffic(self, *, month: str, detailed: bool = False, force: bool = False, **request_options: Any) -> Any:
        """Download freeway traffic"""
        return await self._call_operation('GET', '/downloads/freeway_traffic/{month}.csv.gz', {'month': month}, parameters=(('month', 'path', True),), origin=True, binary=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_index_fuel_price(self, *, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DownloadIndex:
        """Download index fuel price"""
        return await self._call_operation('GET', '/downloads/fuel_price/index.json', {}, response_type=models.DownloadIndex, origin=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_fuel_price(self, *, month: str, detailed: bool = False, force: bool = False, **request_options: Any) -> Any:
        """Download fuel price"""
        return await self._call_operation('GET', '/downloads/fuel_price/{month}.csv.gz', {'month': month}, parameters=(('month', 'path', True),), origin=True, binary=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_index_hog_trade(self, *, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DownloadIndex:
        """Download index hog trade"""
        return await self._call_operation('GET', '/downloads/hog_trade/index.json', {}, response_type=models.DownloadIndex, origin=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_hog_trade(self, *, month: str, detailed: bool = False, force: bool = False, **request_options: Any) -> Any:
        """Download hog trade"""
        return await self._call_operation('GET', '/downloads/hog_trade/{month}.csv.gz', {'month': month}, parameters=(('month', 'path', True),), origin=True, binary=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_index_income_town(self, *, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DownloadIndex:
        """Download index income town"""
        return await self._call_operation('GET', '/downloads/income_town/index.json', {}, response_type=models.DownloadIndex, origin=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_income_town(self, *, month: str, detailed: bool = False, force: bool = False, **request_options: Any) -> Any:
        """Download income town"""
        return await self._call_operation('GET', '/downloads/income_town/{month}.csv.gz', {'month': month}, parameters=(('month', 'path', True),), origin=True, binary=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_index_marine_obs(self, *, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DownloadIndex:
        """Download index marine obs"""
        return await self._call_operation('GET', '/downloads/marine_obs/index.json', {}, response_type=models.DownloadIndex, origin=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_marine_obs(self, *, month: str, detailed: bool = False, force: bool = False, **request_options: Any) -> Any:
        """Download marine obs"""
        return await self._call_operation('GET', '/downloads/marine_obs/{month}.csv.gz', {'month': month}, parameters=(('month', 'path', True),), origin=True, binary=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_index_nhi_visit(self, *, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DownloadIndex:
        """Download index nhi visit"""
        return await self._call_operation('GET', '/downloads/nhi_visit/index.json', {}, response_type=models.DownloadIndex, origin=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_nhi_visit(self, *, month: str, detailed: bool = False, force: bool = False, **request_options: Any) -> Any:
        """Download nhi visit"""
        return await self._call_operation('GET', '/downloads/nhi_visit/{month}.csv.gz', {'month': month}, parameters=(('month', 'path', True),), origin=True, binary=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_index_population_year(self, *, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DownloadIndex:
        """Download index population year"""
        return await self._call_operation('GET', '/downloads/population_year/index.json', {}, response_type=models.DownloadIndex, origin=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_population_year(self, *, month: str, detailed: bool = False, force: bool = False, **request_options: Any) -> Any:
        """Download population year"""
        return await self._call_operation('GET', '/downloads/population_year/{month}.csv.gz', {'month': month}, parameters=(('month', 'path', True),), origin=True, binary=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_index_poultry_price(self, *, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DownloadIndex:
        """Download index poultry price"""
        return await self._call_operation('GET', '/downloads/poultry_price/index.json', {}, response_type=models.DownloadIndex, origin=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_poultry_price(self, *, month: str, detailed: bool = False, force: bool = False, **request_options: Any) -> Any:
        """Download poultry price"""
        return await self._call_operation('GET', '/downloads/poultry_price/{month}.csv.gz', {'month': month}, parameters=(('month', 'path', True),), origin=True, binary=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_index_power_gen(self, *, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DownloadIndex:
        """Download index power gen"""
        return await self._call_operation('GET', '/downloads/power_gen/index.json', {}, response_type=models.DownloadIndex, origin=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_power_gen(self, *, month: str, detailed: bool = False, force: bool = False, **request_options: Any) -> Any:
        """Download power gen"""
        return await self._call_operation('GET', '/downloads/power_gen/{month}.csv.gz', {'month': month}, parameters=(('month', 'path', True),), origin=True, binary=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_index_power_load(self, *, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DownloadIndex:
        """Download index power load"""
        return await self._call_operation('GET', '/downloads/power_load/index.json', {}, response_type=models.DownloadIndex, origin=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_power_load(self, *, month: str, detailed: bool = False, force: bool = False, **request_options: Any) -> Any:
        """Download power load"""
        return await self._call_operation('GET', '/downloads/power_load/{month}.csv.gz', {'month': month}, parameters=(('month', 'path', True),), origin=True, binary=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_index_power_outage(self, *, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DownloadIndex:
        """Download index power outage"""
        return await self._call_operation('GET', '/downloads/power_outage/index.json', {}, response_type=models.DownloadIndex, origin=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_power_outage(self, *, month: str, detailed: bool = False, force: bool = False, **request_options: Any) -> Any:
        """Download power outage"""
        return await self._call_operation('GET', '/downloads/power_outage/{month}.csv.gz', {'month': month}, parameters=(('month', 'path', True),), origin=True, binary=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_index_power_peak_daily(self, *, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DownloadIndex:
        """Download index power peak daily"""
        return await self._call_operation('GET', '/downloads/power_peak_daily/index.json', {}, response_type=models.DownloadIndex, origin=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_power_peak_daily(self, *, month: str, detailed: bool = False, force: bool = False, **request_options: Any) -> Any:
        """Download power peak daily"""
        return await self._call_operation('GET', '/downloads/power_peak_daily/{month}.csv.gz', {'month': month}, parameters=(('month', 'path', True),), origin=True, binary=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_index_power_region(self, *, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DownloadIndex:
        """Download index power region"""
        return await self._call_operation('GET', '/downloads/power_region/index.json', {}, response_type=models.DownloadIndex, origin=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_power_region(self, *, month: str, detailed: bool = False, force: bool = False, **request_options: Any) -> Any:
        """Download power region"""
        return await self._call_operation('GET', '/downloads/power_region/{month}.csv.gz', {'month': month}, parameters=(('month', 'path', True),), origin=True, binary=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_index_power_sales(self, *, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DownloadIndex:
        """Download index power sales"""
        return await self._call_operation('GET', '/downloads/power_sales/index.json', {}, response_type=models.DownloadIndex, origin=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_power_sales(self, *, month: str, detailed: bool = False, force: bool = False, **request_options: Any) -> Any:
        """Download power sales"""
        return await self._call_operation('GET', '/downloads/power_sales/{month}.csv.gz', {'month': month}, parameters=(('month', 'path', True),), origin=True, binary=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_index_power_supply_daily(self, *, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DownloadIndex:
        """Download index power supply daily"""
        return await self._call_operation('GET', '/downloads/power_supply_daily/index.json', {}, response_type=models.DownloadIndex, origin=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_power_supply_daily(self, *, month: str, detailed: bool = False, force: bool = False, **request_options: Any) -> Any:
        """Download power supply daily"""
        return await self._call_operation('GET', '/downloads/power_supply_daily/{month}.csv.gz', {'month': month}, parameters=(('month', 'path', True),), origin=True, binary=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_index_power_supply_forecast(self, *, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DownloadIndex:
        """Download index power supply forecast"""
        return await self._call_operation('GET', '/downloads/power_supply_forecast/index.json', {}, response_type=models.DownloadIndex, origin=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_power_supply_forecast(self, *, month: str, detailed: bool = False, force: bool = False, **request_options: Any) -> Any:
        """Download power supply forecast"""
        return await self._call_operation('GET', '/downloads/power_supply_forecast/{month}.csv.gz', {'month': month}, parameters=(('month', 'path', True),), origin=True, binary=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_index_rail_alert(self, *, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DownloadIndex:
        """Download index rail alert"""
        return await self._call_operation('GET', '/downloads/rail_alert/index.json', {}, response_type=models.DownloadIndex, origin=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_rail_alert(self, *, month: str, detailed: bool = False, force: bool = False, **request_options: Any) -> Any:
        """Download rail alert"""
        return await self._call_operation('GET', '/downloads/rail_alert/{month}.csv.gz', {'month': month}, parameters=(('month', 'path', True),), origin=True, binary=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_index_rain_obs(self, *, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DownloadIndex:
        """Download index rain obs"""
        return await self._call_operation('GET', '/downloads/rain_obs/index.json', {}, response_type=models.DownloadIndex, origin=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_rain_obs(self, *, month: str, detailed: bool = False, force: bool = False, **request_options: Any) -> Any:
        """Download rain obs"""
        return await self._call_operation('GET', '/downloads/rain_obs/{month}.csv.gz', {'month': month}, parameters=(('month', 'path', True),), origin=True, binary=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_index_real_estate(self, *, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DownloadIndex:
        """Download index real estate"""
        return await self._call_operation('GET', '/downloads/real_estate/index.json', {}, response_type=models.DownloadIndex, origin=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_real_estate(self, *, month: str, detailed: bool = False, force: bool = False, **request_options: Any) -> Any:
        """Download real estate"""
        return await self._call_operation('GET', '/downloads/real_estate/{month}.csv.gz', {'month': month}, parameters=(('month', 'path', True),), origin=True, binary=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_index_renewable_month(self, *, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DownloadIndex:
        """Download index renewable month"""
        return await self._call_operation('GET', '/downloads/renewable_month/index.json', {}, response_type=models.DownloadIndex, origin=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_renewable_month(self, *, month: str, detailed: bool = False, force: bool = False, **request_options: Any) -> Any:
        """Download renewable month"""
        return await self._call_operation('GET', '/downloads/renewable_month/{month}.csv.gz', {'month': month}, parameters=(('month', 'path', True),), origin=True, binary=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_index_reservoir_obs(self, *, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DownloadIndex:
        """Download index reservoir obs"""
        return await self._call_operation('GET', '/downloads/reservoir_obs/index.json', {}, response_type=models.DownloadIndex, origin=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_reservoir_obs(self, *, month: str, detailed: bool = False, force: bool = False, **request_options: Any) -> Any:
        """Download reservoir obs"""
        return await self._call_operation('GET', '/downloads/reservoir_obs/{month}.csv.gz', {'month': month}, parameters=(('month', 'path', True),), origin=True, binary=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_index_river_level(self, *, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DownloadIndex:
        """Download index river level"""
        return await self._call_operation('GET', '/downloads/river_level/index.json', {}, response_type=models.DownloadIndex, origin=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_river_level(self, *, month: str, detailed: bool = False, force: bool = False, **request_options: Any) -> Any:
        """Download river level"""
        return await self._call_operation('GET', '/downloads/river_level/{month}.csv.gz', {'month': month}, parameters=(('month', 'path', True),), origin=True, binary=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_index_river_quality(self, *, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DownloadIndex:
        """Download index river quality"""
        return await self._call_operation('GET', '/downloads/river_quality/index.json', {}, response_type=models.DownloadIndex, origin=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_river_quality(self, *, month: str, detailed: bool = False, force: bool = False, **request_options: Any) -> Any:
        """Download river quality"""
        return await self._call_operation('GET', '/downloads/river_quality/{month}.csv.gz', {'month': month}, parameters=(('month', 'path', True),), origin=True, binary=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_index_school_students(self, *, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DownloadIndex:
        """Download index school students"""
        return await self._call_operation('GET', '/downloads/school_students/index.json', {}, response_type=models.DownloadIndex, origin=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_school_students(self, *, month: str, detailed: bool = False, force: bool = False, **request_options: Any) -> Any:
        """Download school students"""
        return await self._call_operation('GET', '/downloads/school_students/{month}.csv.gz', {'month': month}, parameters=(('month', 'path', True),), origin=True, binary=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_index_shelter_report(self, *, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DownloadIndex:
        """Download index shelter report"""
        return await self._call_operation('GET', '/downloads/shelter_report/index.json', {}, response_type=models.DownloadIndex, origin=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_shelter_report(self, *, month: str, detailed: bool = False, force: bool = False, **request_options: Any) -> Any:
        """Download shelter report"""
        return await self._call_operation('GET', '/downloads/shelter_report/{month}.csv.gz', {'month': month}, parameters=(('month', 'path', True),), origin=True, binary=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_index_shelter_stats(self, *, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DownloadIndex:
        """Download index shelter stats"""
        return await self._call_operation('GET', '/downloads/shelter_stats/index.json', {}, response_type=models.DownloadIndex, origin=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_shelter_stats(self, *, month: str, detailed: bool = False, force: bool = False, **request_options: Any) -> Any:
        """Download shelter stats"""
        return await self._call_operation('GET', '/downloads/shelter_stats/{month}.csv.gz', {'month': month}, parameters=(('month', 'path', True),), origin=True, binary=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_index_sun_moon(self, *, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DownloadIndex:
        """Download index sun moon"""
        return await self._call_operation('GET', '/downloads/sun_moon/index.json', {}, response_type=models.DownloadIndex, origin=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_sun_moon(self, *, month: str, detailed: bool = False, force: bool = False, **request_options: Any) -> Any:
        """Download sun moon"""
        return await self._call_operation('GET', '/downloads/sun_moon/{month}.csv.gz', {'month': month}, parameters=(('month', 'path', True),), origin=True, binary=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_index_tra_live(self, *, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DownloadIndex:
        """Download index tra live"""
        return await self._call_operation('GET', '/downloads/tra_live/index.json', {}, response_type=models.DownloadIndex, origin=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_tra_live(self, *, month: str, detailed: bool = False, force: bool = False, **request_options: Any) -> Any:
        """Download tra live"""
        return await self._call_operation('GET', '/downloads/tra_live/{month}.csv.gz', {'month': month}, parameters=(('month', 'path', True),), origin=True, binary=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_index_traffic_accident(self, *, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DownloadIndex:
        """Download index traffic accident"""
        return await self._call_operation('GET', '/downloads/traffic_accident/index.json', {}, response_type=models.DownloadIndex, origin=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_traffic_accident(self, *, month: str, detailed: bool = False, force: bool = False, **request_options: Any) -> Any:
        """Download traffic accident"""
        return await self._call_operation('GET', '/downloads/traffic_accident/{month}.csv.gz', {'month': month}, parameters=(('month', 'path', True),), origin=True, binary=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_index_tsunami(self, *, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DownloadIndex:
        """Download index tsunami"""
        return await self._call_operation('GET', '/downloads/tsunami/index.json', {}, response_type=models.DownloadIndex, origin=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_tsunami(self, *, month: str, detailed: bool = False, force: bool = False, **request_options: Any) -> Any:
        """Download tsunami"""
        return await self._call_operation('GET', '/downloads/tsunami/{month}.csv.gz', {'month': month}, parameters=(('month', 'path', True),), origin=True, binary=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_index_typhoon_track(self, *, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DownloadIndex:
        """Download index typhoon track"""
        return await self._call_operation('GET', '/downloads/typhoon_track/index.json', {}, response_type=models.DownloadIndex, origin=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_typhoon_track(self, *, month: str, detailed: bool = False, force: bool = False, **request_options: Any) -> Any:
        """Download typhoon track"""
        return await self._call_operation('GET', '/downloads/typhoon_track/{month}.csv.gz', {'month': month}, parameters=(('month', 'path', True),), origin=True, binary=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_index_typhoon_warning(self, *, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DownloadIndex:
        """Download index typhoon warning"""
        return await self._call_operation('GET', '/downloads/typhoon_warning/index.json', {}, response_type=models.DownloadIndex, origin=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_typhoon_warning(self, *, month: str, detailed: bool = False, force: bool = False, **request_options: Any) -> Any:
        """Download typhoon warning"""
        return await self._call_operation('GET', '/downloads/typhoon_warning/{month}.csv.gz', {'month': month}, parameters=(('month', 'path', True),), origin=True, binary=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_index_uv_obs(self, *, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DownloadIndex:
        """Download index uv obs"""
        return await self._call_operation('GET', '/downloads/uv_obs/index.json', {}, response_type=models.DownloadIndex, origin=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_uv_obs(self, *, month: str, detailed: bool = False, force: bool = False, **request_options: Any) -> Any:
        """Download uv obs"""
        return await self._call_operation('GET', '/downloads/uv_obs/{month}.csv.gz', {'month': month}, parameters=(('month', 'path', True),), origin=True, binary=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_index_vital_month(self, *, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DownloadIndex:
        """Download index vital month"""
        return await self._call_operation('GET', '/downloads/vital_month/index.json', {}, response_type=models.DownloadIndex, origin=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_vital_month(self, *, month: str, detailed: bool = False, force: bool = False, **request_options: Any) -> Any:
        """Download vital month"""
        return await self._call_operation('GET', '/downloads/vital_month/{month}.csv.gz', {'month': month}, parameters=(('month', 'path', True),), origin=True, binary=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_index_waste(self, *, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DownloadIndex:
        """Download index waste"""
        return await self._call_operation('GET', '/downloads/waste/index.json', {}, response_type=models.DownloadIndex, origin=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_waste(self, *, month: str, detailed: bool = False, force: bool = False, **request_options: Any) -> Any:
        """Download waste"""
        return await self._call_operation('GET', '/downloads/waste/{month}.csv.gz', {'month': month}, parameters=(('month', 'path', True),), origin=True, binary=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_index_water_outage(self, *, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DownloadIndex:
        """Download index water outage"""
        return await self._call_operation('GET', '/downloads/water_outage/index.json', {}, response_type=models.DownloadIndex, origin=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_water_outage(self, *, month: str, detailed: bool = False, force: bool = False, **request_options: Any) -> Any:
        """Download water outage"""
        return await self._call_operation('GET', '/downloads/water_outage/{month}.csv.gz', {'month': month}, parameters=(('month', 'path', True),), origin=True, binary=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_index_water_outage_taipei(self, *, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DownloadIndex:
        """Download index water outage taipei"""
        return await self._call_operation('GET', '/downloads/water_outage_taipei/index.json', {}, response_type=models.DownloadIndex, origin=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_water_outage_taipei(self, *, month: str, detailed: bool = False, force: bool = False, **request_options: Any) -> Any:
        """Download water outage taipei"""
        return await self._call_operation('GET', '/downloads/water_outage_taipei/{month}.csv.gz', {'month': month}, parameters=(('month', 'path', True),), origin=True, binary=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_index_weather_advisory(self, *, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DownloadIndex:
        """Download index weather advisory"""
        return await self._call_operation('GET', '/downloads/weather_advisory/index.json', {}, response_type=models.DownloadIndex, origin=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_weather_advisory(self, *, month: str, detailed: bool = False, force: bool = False, **request_options: Any) -> Any:
        """Download weather advisory"""
        return await self._call_operation('GET', '/downloads/weather_advisory/{month}.csv.gz', {'month': month}, parameters=(('month', 'path', True),), origin=True, binary=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_index_weather_obs(self, *, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DownloadIndex:
        """Download index weather obs"""
        return await self._call_operation('GET', '/downloads/weather_obs/index.json', {}, response_type=models.DownloadIndex, origin=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_weather_obs(self, *, month: str, detailed: bool = False, force: bool = False, **request_options: Any) -> Any:
        """Download weather obs"""
        return await self._call_operation('GET', '/downloads/weather_obs/{month}.csv.gz', {'month': month}, parameters=(('month', 'path', True),), origin=True, binary=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_index_weather_warning(self, *, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DownloadIndex:
        """Download index weather warning"""
        return await self._call_operation('GET', '/downloads/weather_warning/index.json', {}, response_type=models.DownloadIndex, origin=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_weather_warning(self, *, month: str, detailed: bool = False, force: bool = False, **request_options: Any) -> Any:
        """Download weather warning"""
        return await self._call_operation('GET', '/downloads/weather_warning/{month}.csv.gz', {'month': month}, parameters=(('month', 'path', True),), origin=True, binary=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_index_work_closure(self, *, detailed: bool = False, force: bool = False, **request_options: Any) -> models.DownloadIndex:
        """Download index work closure"""
        return await self._call_operation('GET', '/downloads/work_closure/index.json', {}, response_type=models.DownloadIndex, origin=True, body=MISSING, detailed=detailed, force=force, **request_options)

    async def download_work_closure(self, *, month: str, detailed: bool = False, force: bool = False, **request_options: Any) -> Any:
        """Download work closure"""
        return await self._call_operation('GET', '/downloads/work_closure/{month}.csv.gz', {'month': month}, parameters=(('month', 'path', True),), origin=True, binary=True, body=MISSING, detailed=detailed, force=force, **request_options)
