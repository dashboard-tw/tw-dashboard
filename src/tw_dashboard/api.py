"""Dashboard API operations"""
from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any, Literal

from . import models
from .model import APIResponse
from .utils import MISSING, _Missing


class APIMethods(ABC):
    """API operations"""

    @abstractmethod
    async def _call_operation(self, operation_id: str, arguments: dict[str, Any], *, body: Any = MISSING, detailed: bool = False, **request_options: Any) -> Any:
        """Call an operation"""
        raise NotImplementedError("An API client must implement _call_operation.")

    async def get_token(self, *, body: models.GetTokenBody | dict[str, Any], detailed: bool = False, **request_options: Any) -> models.Token | APIResponse:
        """Get token"""
        return await self._call_operation('getToken', {}, body=body, detailed=detailed, **request_options)

    async def get_embed_code(self, *, slug: str, county: str | _Missing=MISSING, theme: Literal['light', 'dark'] | _Missing=MISSING, width: int | _Missing=MISSING, height: int | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> Any | APIResponse:
        """Get embed code"""
        return await self._call_operation('getEmbedCode', {'slug': slug, 'county': county, 'theme': theme, 'width': width, 'height': height}, body=MISSING, detailed=detailed, **request_options)

    async def list_datasets(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.DatasetSummary] | APIResponse:
        """List datasets"""
        return await self._call_operation('listDatasets', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_aed(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeAedData | APIResponse:
        """Describe aed"""
        return await self._call_operation('describeAed', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_aed(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.Aed] | APIResponse:
        """Latest aed"""
        return await self._call_operation('latestAed', {'county': county, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_aqi_forecast(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeAqiForecastData | APIResponse:
        """Describe aqi forecast"""
        return await self._call_operation('describeAqiForecast', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def history_aqi_forecast(self, *, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.AqiForecast] | APIResponse:
        """History aqi forecast"""
        return await self._call_operation('historyAqiForecast', {'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_aqi_forecast(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.AqiForecast] | APIResponse:
        """Latest aqi forecast"""
        return await self._call_operation('latestAqiForecast', {'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_aqi_obs(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeAqiObsData | APIResponse:
        """Describe aqi obs"""
        return await self._call_operation('describeAqiObs', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def history_aqi_obs(self, *, county: str | _Missing=MISSING, site: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.AqiObs] | APIResponse:
        """History aqi obs"""
        return await self._call_operation('historyAqiObs', {'county': county, 'site': site, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_aqi_obs(self, *, county: str | _Missing=MISSING, site: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.AqiObs] | APIResponse:
        """Latest aqi obs"""
        return await self._call_operation('latestAqiObs', {'county': county, 'site': site, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def sites_aqi_obs(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.AqiObsSite] | APIResponse:
        """Sites aqi obs"""
        return await self._call_operation('sitesAqiObs', {'county': county, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_bike_availability(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeBikeAvailabilityData | APIResponse:
        """Describe bike availability"""
        return await self._call_operation('describeBikeAvailability', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def history_bike_availability(self, *, county: str | _Missing=MISSING, site: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.BikeAvailability] | APIResponse:
        """History bike availability"""
        return await self._call_operation('historyBikeAvailability', {'county': county, 'site': site, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_bike_availability(self, *, county: str | _Missing=MISSING, site: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.BikeAvailabilityNow] | APIResponse:
        """Latest bike availability"""
        return await self._call_operation('latestBikeAvailability', {'county': county, 'site': site, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def sites_bike_availability(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.BikeAvailabilitySite] | APIResponse:
        """Sites bike availability"""
        return await self._call_operation('sitesBikeAvailability', {'county': county, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_building_permit(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeBuildingPermitData | APIResponse:
        """Describe building permit"""
        return await self._call_operation('describeBuildingPermit', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_building_permit(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.BuildingPermit] | APIResponse:
        """Latest building permit"""
        return await self._call_operation('latestBuildingPermit', {'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_bus_stop(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeBusStopData | APIResponse:
        """Describe bus stop"""
        return await self._call_operation('describeBusStop', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_bus_stop(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.BusStop] | APIResponse:
        """Latest bus stop"""
        return await self._call_operation('latestBusStop', {'county': county, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_cancer_incidence(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeCancerIncidenceData | APIResponse:
        """Describe cancer incidence"""
        return await self._call_operation('describeCancerIncidence', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_cancer_incidence(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.CancerIncidence] | APIResponse:
        """Latest cancer incidence"""
        return await self._call_operation('latestCancerIncidence', {'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_car_park(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeCarParkData | APIResponse:
        """Describe car park"""
        return await self._call_operation('describeCarPark', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_car_park(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.CarPark] | APIResponse:
        """Latest car park"""
        return await self._call_operation('latestCarPark', {'county': county, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_childcare_center(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeChildcareCenterData | APIResponse:
        """Describe childcare center"""
        return await self._call_operation('describeChildcareCenter', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_childcare_center(self, *, county: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.ChildcareCenter] | APIResponse:
        """Latest childcare center"""
        return await self._call_operation('latestChildcareCenter', {'county': county, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_climate(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeClimateData | APIResponse:
        """Describe climate"""
        return await self._call_operation('describeClimate', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def history_climate(self, *, site: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.Climate] | APIResponse:
        """History climate"""
        return await self._call_operation('historyClimate', {'site': site, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_climate(self, *, site: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.Climate] | APIResponse:
        """Latest climate"""
        return await self._call_operation('latestClimate', {'site': site, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def sites_climate(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.ClimateSite] | APIResponse:
        """Sites climate"""
        return await self._call_operation('sitesClimate', {'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_cloud_layer(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeCloudLayerData | APIResponse:
        """Describe cloud layer"""
        return await self._call_operation('describeCloudLayer', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def history_cloud_layer(self, *, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.CloudLayer] | APIResponse:
        """History cloud layer"""
        return await self._call_operation('historyCloudLayer', {'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_cloud_layer(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.CloudLayer] | APIResponse:
        """Latest cloud layer"""
        return await self._call_operation('latestCloudLayer', {'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_county_forecast(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeCountyForecastData | APIResponse:
        """Describe county forecast"""
        return await self._call_operation('describeCountyForecast', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def history_county_forecast(self, *, county: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.CountyForecast] | APIResponse:
        """History county forecast"""
        return await self._call_operation('historyCountyForecast', {'county': county, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_county_forecast(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.CountyForecast] | APIResponse:
        """Latest county forecast"""
        return await self._call_operation('latestCountyForecast', {'county': county, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_crime_month(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeCrimeMonthData | APIResponse:
        """Describe crime month"""
        return await self._call_operation('describeCrimeMonth', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def history_crime_month(self, *, county: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.CrimeMonth] | APIResponse:
        """History crime month"""
        return await self._call_operation('historyCrimeMonth', {'county': county, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_crime_month(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.CrimeMonth] | APIResponse:
        """Latest crime month"""
        return await self._call_operation('latestCrimeMonth', {'county': county, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_crop_output(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeCropOutputData | APIResponse:
        """Describe crop output"""
        return await self._call_operation('describeCropOutput', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_crop_output(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.CropOutput] | APIResponse:
        """Latest crop output"""
        return await self._call_operation('latestCropOutput', {'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_death_cause(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeDeathCauseData | APIResponse:
        """Describe death cause"""
        return await self._call_operation('describeDeathCause', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_death_cause(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.DeathCause] | APIResponse:
        """Latest death cause"""
        return await self._call_operation('latestDeathCause', {'county': county, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_debris_alert(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeDebrisAlertData | APIResponse:
        """Describe debris alert"""
        return await self._call_operation('describeDebrisAlert', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def history_debris_alert(self, *, county: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.DebrisAlert] | APIResponse:
        """History debris alert"""
        return await self._call_operation('historyDebrisAlert', {'county': county, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_debris_alert(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.DebrisAlert] | APIResponse:
        """Latest debris alert"""
        return await self._call_operation('latestDebrisAlert', {'county': county, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_dengue_daily(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeDengueDailyData | APIResponse:
        """Describe dengue daily"""
        return await self._call_operation('describeDengueDaily', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def history_dengue_daily(self, *, county: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.DengueDaily] | APIResponse:
        """History dengue daily"""
        return await self._call_operation('historyDengueDaily', {'county': county, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_dengue_daily(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.DengueDaily] | APIResponse:
        """Latest dengue daily"""
        return await self._call_operation('latestDengueDaily', {'county': county, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_disaster_alert(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeDisasterAlertData | APIResponse:
        """Describe disaster alert"""
        return await self._call_operation('describeDisasterAlert', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def history_disaster_alert(self, *, county: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.DisasterAlert] | APIResponse:
        """History disaster alert"""
        return await self._call_operation('historyDisasterAlert', {'county': county, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_disaster_alert(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.DisasterAlert] | APIResponse:
        """Latest disaster alert"""
        return await self._call_operation('latestDisasterAlert', {'county': county, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_drug_claim(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeDrugClaimData | APIResponse:
        """Describe drug claim"""
        return await self._call_operation('describeDrugClaim', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_drug_claim(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.DrugClaim] | APIResponse:
        """Latest drug claim"""
        return await self._call_operation('latestDrugClaim', {'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_earthquake(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeEarthquakeData | APIResponse:
        """Describe earthquake"""
        return await self._call_operation('describeEarthquake', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def history_earthquake(self, *, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.Earthquake] | APIResponse:
        """History earthquake"""
        return await self._call_operation('historyEarthquake', {'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_earthquake(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.Earthquake] | APIResponse:
        """Latest earthquake"""
        return await self._call_operation('latestEarthquake', {'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_earthquake_local(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeEarthquakeLocalData | APIResponse:
        """Describe earthquake local"""
        return await self._call_operation('describeEarthquakeLocal', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def history_earthquake_local(self, *, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.EarthquakeLocal] | APIResponse:
        """History earthquake local"""
        return await self._call_operation('historyEarthquakeLocal', {'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_earthquake_local(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.EarthquakeLocal] | APIResponse:
        """Latest earthquake local"""
        return await self._call_operation('latestEarthquakeLocal', {'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_econ_indicator(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeEconIndicatorData | APIResponse:
        """Describe econ indicator"""
        return await self._call_operation('describeEconIndicator', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def history_econ_indicator(self, *, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.EconIndicator] | APIResponse:
        """History econ indicator"""
        return await self._call_operation('historyEconIndicator', {'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_econ_indicator(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.EconIndicator] | APIResponse:
        """Latest econ indicator"""
        return await self._call_operation('latestEconIndicator', {'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_election(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeElectionData | APIResponse:
        """Describe election"""
        return await self._call_operation('describeElection', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_election(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.Election] | APIResponse:
        """Latest election"""
        return await self._call_operation('latestElection', {'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_election_live(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeElectionLiveData | APIResponse:
        """Describe election live"""
        return await self._call_operation('describeElectionLive', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_election_live(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.ElectionLive] | APIResponse:
        """Latest election live"""
        return await self._call_operation('latestElectionLive', {'county': county, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_er_crowding(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeErCrowdingData | APIResponse:
        """Describe er crowding"""
        return await self._call_operation('describeErCrowding', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_er_crowding(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.ErCrowding] | APIResponse:
        """Latest er crowding"""
        return await self._call_operation('latestErCrowding', {'county': county, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_ev_live(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeEvLiveData | APIResponse:
        """Describe ev live"""
        return await self._call_operation('describeEvLive', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def history_ev_live(self, *, county: str | _Missing=MISSING, site: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.EvLive] | APIResponse:
        """History ev live"""
        return await self._call_operation('historyEvLive', {'county': county, 'site': site, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_ev_live(self, *, county: str | _Missing=MISSING, site: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.EvLiveNow] | APIResponse:
        """Latest ev live"""
        return await self._call_operation('latestEvLive', {'county': county, 'site': site, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def sites_ev_live(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.EvLiveSite] | APIResponse:
        """Sites ev live"""
        return await self._call_operation('sitesEvLive', {'county': county, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_farm_price(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeFarmPriceData | APIResponse:
        """Describe farm price"""
        return await self._call_operation('describeFarmPrice', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def history_farm_price(self, *, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.FarmPrice] | APIResponse:
        """History farm price"""
        return await self._call_operation('historyFarmPrice', {'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_farm_price(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.FarmPrice] | APIResponse:
        """Latest farm price"""
        return await self._call_operation('latestFarmPrice', {'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_fire_incident(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeFireIncidentData | APIResponse:
        """Describe fire incident"""
        return await self._call_operation('describeFireIncident', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def history_fire_incident(self, *, county: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.FireIncident] | APIResponse:
        """History fire incident"""
        return await self._call_operation('historyFireIncident', {'county': county, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_fire_incident(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.FireIncident] | APIResponse:
        """Latest fire incident"""
        return await self._call_operation('latestFireIncident', {'county': county, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_fishery(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeFisheryData | APIResponse:
        """Describe fishery"""
        return await self._call_operation('describeFishery', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_fishery(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.Fishery] | APIResponse:
        """Latest fishery"""
        return await self._call_operation('latestFishery', {'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_flight(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeFlightData | APIResponse:
        """Describe flight"""
        return await self._call_operation('describeFlight', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def history_flight(self, *, county: str | _Missing=MISSING, site: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.Flight] | APIResponse:
        """History flight"""
        return await self._call_operation('historyFlight', {'county': county, 'site': site, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_flight(self, *, county: str | _Missing=MISSING, site: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.Flight] | APIResponse:
        """Latest flight"""
        return await self._call_operation('latestFlight', {'county': county, 'site': site, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def sites_flight(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.FlightSite] | APIResponse:
        """Sites flight"""
        return await self._call_operation('sitesFlight', {'county': county, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_flood_sensor(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeFloodSensorData | APIResponse:
        """Describe flood sensor"""
        return await self._call_operation('describeFloodSensor', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def history_flood_sensor(self, *, county: str | _Missing=MISSING, site: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.FloodSensor] | APIResponse:
        """History flood sensor"""
        return await self._call_operation('historyFloodSensor', {'county': county, 'site': site, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_flood_sensor(self, *, county: str | _Missing=MISSING, site: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.FloodSensor] | APIResponse:
        """Latest flood sensor"""
        return await self._call_operation('latestFloodSensor', {'county': county, 'site': site, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def sites_flood_sensor(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.FloodSensorSite] | APIResponse:
        """Sites flood sensor"""
        return await self._call_operation('sitesFloodSensor', {'county': county, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_food_rejection(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeFoodRejectionData | APIResponse:
        """Describe food rejection"""
        return await self._call_operation('describeFoodRejection', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def history_food_rejection(self, *, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.FoodRejection] | APIResponse:
        """History food rejection"""
        return await self._call_operation('historyFoodRejection', {'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_food_rejection(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.FoodRejection] | APIResponse:
        """Latest food rejection"""
        return await self._call_operation('latestFoodRejection', {'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_foreign_resident(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeForeignResidentData | APIResponse:
        """Describe foreign resident"""
        return await self._call_operation('describeForeignResident', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def history_foreign_resident(self, *, county: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.ForeignResident] | APIResponse:
        """History foreign resident"""
        return await self._call_operation('historyForeignResident', {'county': county, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_foreign_resident(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.ForeignResident] | APIResponse:
        """Latest foreign resident"""
        return await self._call_operation('latestForeignResident', {'county': county, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_freeway_traffic(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeFreewayTrafficData | APIResponse:
        """Describe freeway traffic"""
        return await self._call_operation('describeFreewayTraffic', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def history_freeway_traffic(self, *, county: str | _Missing=MISSING, site: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.FreewayTraffic] | APIResponse:
        """History freeway traffic"""
        return await self._call_operation('historyFreewayTraffic', {'county': county, 'site': site, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_freeway_traffic(self, *, county: str | _Missing=MISSING, site: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.FreewayTraffic] | APIResponse:
        """Latest freeway traffic"""
        return await self._call_operation('latestFreewayTraffic', {'county': county, 'site': site, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def sites_freeway_traffic(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.FreewayTrafficSite] | APIResponse:
        """Sites freeway traffic"""
        return await self._call_operation('sitesFreewayTraffic', {'county': county, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_fuel_price(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeFuelPriceData | APIResponse:
        """Describe fuel price"""
        return await self._call_operation('describeFuelPrice', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def history_fuel_price(self, *, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.FuelPrice] | APIResponse:
        """History fuel price"""
        return await self._call_operation('historyFuelPrice', {'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_fuel_price(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.FuelPrice] | APIResponse:
        """Latest fuel price"""
        return await self._call_operation('latestFuelPrice', {'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_fuel_station(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeFuelStationData | APIResponse:
        """Describe fuel station"""
        return await self._call_operation('describeFuelStation', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_fuel_station(self, *, county: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.FuelStation] | APIResponse:
        """Latest fuel station"""
        return await self._call_operation('latestFuelStation', {'county': county, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_health_weather(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeHealthWeatherData | APIResponse:
        """Describe health weather"""
        return await self._call_operation('describeHealthWeather', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_health_weather(self, *, county: str | _Missing=MISSING, site: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.HealthWeatherNow] | APIResponse:
        """Latest health weather"""
        return await self._call_operation('latestHealthWeather', {'county': county, 'site': site, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def sites_health_weather(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.HealthWeatherSite] | APIResponse:
        """Sites health weather"""
        return await self._call_operation('sitesHealthWeather', {'county': county, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_hog_trade(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeHogTradeData | APIResponse:
        """Describe hog trade"""
        return await self._call_operation('describeHogTrade', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def history_hog_trade(self, *, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.HogTrade] | APIResponse:
        """History hog trade"""
        return await self._call_operation('historyHogTrade', {'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_hog_trade(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.HogTrade] | APIResponse:
        """Latest hog trade"""
        return await self._call_operation('latestHogTrade', {'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_home_care(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeHomeCareData | APIResponse:
        """Describe home care"""
        return await self._call_operation('describeHomeCare', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_home_care(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.HomeCare] | APIResponse:
        """Latest home care"""
        return await self._call_operation('latestHomeCare', {'county': county, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_imaging_device(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeImagingDeviceData | APIResponse:
        """Describe imaging device"""
        return await self._call_operation('describeImagingDevice', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_imaging_device(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.ImagingDevice] | APIResponse:
        """Latest imaging device"""
        return await self._call_operation('latestImagingDevice', {'county': county, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_income_town(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeIncomeTownData | APIResponse:
        """Describe income town"""
        return await self._call_operation('describeIncomeTown', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def history_income_town(self, *, county: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.IncomeTown] | APIResponse:
        """History income town"""
        return await self._call_operation('historyIncomeTown', {'county': county, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_income_town(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.IncomeTown] | APIResponse:
        """Latest income town"""
        return await self._call_operation('latestIncomeTown', {'county': county, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_industry_stat(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeIndustryStatData | APIResponse:
        """Describe industry stat"""
        return await self._call_operation('describeIndustryStat', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_industry_stat(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.IndustryStat] | APIResponse:
        """Latest industry stat"""
        return await self._call_operation('latestIndustryStat', {'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_library(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeLibraryData | APIResponse:
        """Describe library"""
        return await self._call_operation('describeLibrary', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_library(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.Library] | APIResponse:
        """Latest library"""
        return await self._call_operation('latestLibrary', {'county': county, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_low_income(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeLowIncomeData | APIResponse:
        """Describe low income"""
        return await self._call_operation('describeLowIncome', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_low_income(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.LowIncome] | APIResponse:
        """Latest low income"""
        return await self._call_operation('latestLowIncome', {'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_ltc_facility(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeLtcFacilityData | APIResponse:
        """Describe ltc facility"""
        return await self._call_operation('describeLtcFacility', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_ltc_facility(self, *, county: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.LtcFacility] | APIResponse:
        """Latest ltc facility"""
        return await self._call_operation('latestLtcFacility', {'county': county, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_marine_obs(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeMarineObsData | APIResponse:
        """Describe marine obs"""
        return await self._call_operation('describeMarineObs', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def history_marine_obs(self, *, county: str | _Missing=MISSING, site: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.MarineObs] | APIResponse:
        """History marine obs"""
        return await self._call_operation('historyMarineObs', {'county': county, 'site': site, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_marine_obs(self, *, county: str | _Missing=MISSING, site: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.MarineObs] | APIResponse:
        """Latest marine obs"""
        return await self._call_operation('latestMarineObs', {'county': county, 'site': site, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def sites_marine_obs(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.MarineObsSite] | APIResponse:
        """Sites marine obs"""
        return await self._call_operation('sitesMarineObs', {'county': county, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_market_daily(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeMarketDailyData | APIResponse:
        """Describe market daily"""
        return await self._call_operation('describeMarketDaily', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_market_daily(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.MarketDaily] | APIResponse:
        """Latest market daily"""
        return await self._call_operation('latestMarketDaily', {'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_medical_facility(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeMedicalFacilityData | APIResponse:
        """Describe medical facility"""
        return await self._call_operation('describeMedicalFacility', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_medical_facility(self, *, county: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.MedicalFacility] | APIResponse:
        """Latest medical facility"""
        return await self._call_operation('latestMedicalFacility', {'county': county, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_nhi_indicator(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeNhiIndicatorData | APIResponse:
        """Describe nhi indicator"""
        return await self._call_operation('describeNhiIndicator', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_nhi_indicator(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.NhiIndicator] | APIResponse:
        """Latest nhi indicator"""
        return await self._call_operation('latestNhiIndicator', {'county': county, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_nhi_visit(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeNhiVisitData | APIResponse:
        """Describe nhi visit"""
        return await self._call_operation('describeNhiVisit', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def history_nhi_visit(self, *, county: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.NhiVisit] | APIResponse:
        """History nhi visit"""
        return await self._call_operation('historyNhiVisit', {'county': county, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_nhi_visit(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.NhiVisit] | APIResponse:
        """Latest nhi visit"""
        return await self._call_operation('latestNhiVisit', {'county': county, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_occ_injury(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeOccInjuryData | APIResponse:
        """Describe occ injury"""
        return await self._call_operation('describeOccInjury', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_occ_injury(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.OccInjury] | APIResponse:
        """Latest occ injury"""
        return await self._call_operation('latestOccInjury', {'county': county, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_parental_leave(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeParentalLeaveData | APIResponse:
        """Describe parental leave"""
        return await self._call_operation('describeParentalLeave', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_parental_leave(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.ParentalLeave] | APIResponse:
        """Latest parental leave"""
        return await self._call_operation('latestParentalLeave', {'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_population_year(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribePopulationYearData | APIResponse:
        """Describe population year"""
        return await self._call_operation('describePopulationYear', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def history_population_year(self, *, county: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.PopulationYear] | APIResponse:
        """History population year"""
        return await self._call_operation('historyPopulationYear', {'county': county, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_population_year(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.PopulationYear] | APIResponse:
        """Latest population year"""
        return await self._call_operation('latestPopulationYear', {'county': county, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_poultry_price(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribePoultryPriceData | APIResponse:
        """Describe poultry price"""
        return await self._call_operation('describePoultryPrice', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def history_poultry_price(self, *, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.PoultryPrice] | APIResponse:
        """History poultry price"""
        return await self._call_operation('historyPoultryPrice', {'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_poultry_price(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.PoultryPrice] | APIResponse:
        """Latest poultry price"""
        return await self._call_operation('latestPoultryPrice', {'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_power_gen(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribePowerGenData | APIResponse:
        """Describe power gen"""
        return await self._call_operation('describePowerGen', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def history_power_gen(self, *, county: str | _Missing=MISSING, site: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.PowerGen] | APIResponse:
        """History power gen"""
        return await self._call_operation('historyPowerGen', {'county': county, 'site': site, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_power_gen(self, *, county: str | _Missing=MISSING, site: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.PowerGen] | APIResponse:
        """Latest power gen"""
        return await self._call_operation('latestPowerGen', {'county': county, 'site': site, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def sites_power_gen(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.PowerGenSite] | APIResponse:
        """Sites power gen"""
        return await self._call_operation('sitesPowerGen', {'county': county, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_power_load(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribePowerLoadData | APIResponse:
        """Describe power load"""
        return await self._call_operation('describePowerLoad', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def history_power_load(self, *, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.PowerLoad] | APIResponse:
        """History power load"""
        return await self._call_operation('historyPowerLoad', {'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_power_load(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.PowerLoad] | APIResponse:
        """Latest power load"""
        return await self._call_operation('latestPowerLoad', {'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_power_outage(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribePowerOutageData | APIResponse:
        """Describe power outage"""
        return await self._call_operation('describePowerOutage', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def history_power_outage(self, *, county: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.PowerOutage] | APIResponse:
        """History power outage"""
        return await self._call_operation('historyPowerOutage', {'county': county, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_power_outage(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.PowerOutage] | APIResponse:
        """Latest power outage"""
        return await self._call_operation('latestPowerOutage', {'county': county, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_power_peak_daily(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribePowerPeakDailyData | APIResponse:
        """Describe power peak daily"""
        return await self._call_operation('describePowerPeakDaily', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def history_power_peak_daily(self, *, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.PowerPeakDaily] | APIResponse:
        """History power peak daily"""
        return await self._call_operation('historyPowerPeakDaily', {'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_power_peak_daily(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.PowerPeakDaily] | APIResponse:
        """Latest power peak daily"""
        return await self._call_operation('latestPowerPeakDaily', {'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_power_region(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribePowerRegionData | APIResponse:
        """Describe power region"""
        return await self._call_operation('describePowerRegion', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def history_power_region(self, *, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.PowerRegion] | APIResponse:
        """History power region"""
        return await self._call_operation('historyPowerRegion', {'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_power_region(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.PowerRegion] | APIResponse:
        """Latest power region"""
        return await self._call_operation('latestPowerRegion', {'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_power_sales(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribePowerSalesData | APIResponse:
        """Describe power sales"""
        return await self._call_operation('describePowerSales', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def history_power_sales(self, *, county: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.PowerSales] | APIResponse:
        """History power sales"""
        return await self._call_operation('historyPowerSales', {'county': county, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_power_sales(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.PowerSales] | APIResponse:
        """Latest power sales"""
        return await self._call_operation('latestPowerSales', {'county': county, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_power_supply_daily(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribePowerSupplyDailyData | APIResponse:
        """Describe power supply daily"""
        return await self._call_operation('describePowerSupplyDaily', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def history_power_supply_daily(self, *, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.PowerSupplyDaily] | APIResponse:
        """History power supply daily"""
        return await self._call_operation('historyPowerSupplyDaily', {'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_power_supply_daily(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.PowerSupplyDaily] | APIResponse:
        """Latest power supply daily"""
        return await self._call_operation('latestPowerSupplyDaily', {'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_power_supply_forecast(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribePowerSupplyForecastData | APIResponse:
        """Describe power supply forecast"""
        return await self._call_operation('describePowerSupplyForecast', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def history_power_supply_forecast(self, *, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.PowerSupplyForecast] | APIResponse:
        """History power supply forecast"""
        return await self._call_operation('historyPowerSupplyForecast', {'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_power_supply_forecast(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.PowerSupplyForecast] | APIResponse:
        """Latest power supply forecast"""
        return await self._call_operation('latestPowerSupplyForecast', {'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_protection_case(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeProtectionCaseData | APIResponse:
        """Describe protection case"""
        return await self._call_operation('describeProtectionCase', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_protection_case(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.ProtectionCase] | APIResponse:
        """Latest protection case"""
        return await self._call_operation('latestProtectionCase', {'county': county, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_public_toilet(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribePublicToiletData | APIResponse:
        """Describe public toilet"""
        return await self._call_operation('describePublicToilet', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_public_toilet(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.PublicToilet] | APIResponse:
        """Latest public toilet"""
        return await self._call_operation('latestPublicToilet', {'county': county, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_radar_image(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeRadarImageData | APIResponse:
        """Describe radar image"""
        return await self._call_operation('describeRadarImage', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def history_radar_image(self, *, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.RadarImage] | APIResponse:
        """History radar image"""
        return await self._call_operation('historyRadarImage', {'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_radar_image(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.RadarImage] | APIResponse:
        """Latest radar image"""
        return await self._call_operation('latestRadarImage', {'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_radar_layer(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeRadarLayerData | APIResponse:
        """Describe radar layer"""
        return await self._call_operation('describeRadarLayer', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def history_radar_layer(self, *, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.RadarLayer] | APIResponse:
        """History radar layer"""
        return await self._call_operation('historyRadarLayer', {'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_radar_layer(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.RadarLayer] | APIResponse:
        """Latest radar layer"""
        return await self._call_operation('latestRadarLayer', {'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_rail_alert(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeRailAlertData | APIResponse:
        """Describe rail alert"""
        return await self._call_operation('describeRailAlert', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def history_rail_alert(self, *, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.RailAlert] | APIResponse:
        """History rail alert"""
        return await self._call_operation('historyRailAlert', {'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_rail_alert(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.RailAlert] | APIResponse:
        """Latest rail alert"""
        return await self._call_operation('latestRailAlert', {'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_rain_obs(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeRainObsData | APIResponse:
        """Describe rain obs"""
        return await self._call_operation('describeRainObs', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def history_rain_obs(self, *, county: str | _Missing=MISSING, site: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.RainObs] | APIResponse:
        """History rain obs"""
        return await self._call_operation('historyRainObs', {'county': county, 'site': site, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_rain_obs(self, *, county: str | _Missing=MISSING, site: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.RainObs] | APIResponse:
        """Latest rain obs"""
        return await self._call_operation('latestRainObs', {'county': county, 'site': site, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def sites_rain_obs(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.RainObsSite] | APIResponse:
        """Sites rain obs"""
        return await self._call_operation('sitesRainObs', {'county': county, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_real_estate(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeRealEstateData | APIResponse:
        """Describe real estate"""
        return await self._call_operation('describeRealEstate', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def history_real_estate(self, *, county: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.RealEstate] | APIResponse:
        """History real estate"""
        return await self._call_operation('historyRealEstate', {'county': county, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_real_estate(self, *, county: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.RealEstate] | APIResponse:
        """Latest real estate"""
        return await self._call_operation('latestRealEstate', {'county': county, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_referendum(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeReferendumData | APIResponse:
        """Describe referendum"""
        return await self._call_operation('describeReferendum', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_referendum(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.Referendum] | APIResponse:
        """Latest referendum"""
        return await self._call_operation('latestReferendum', {'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_renewable_month(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeRenewableMonthData | APIResponse:
        """Describe renewable month"""
        return await self._call_operation('describeRenewableMonth', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def history_renewable_month(self, *, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.RenewableMonth] | APIResponse:
        """History renewable month"""
        return await self._call_operation('historyRenewableMonth', {'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_renewable_month(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.RenewableMonth] | APIResponse:
        """Latest renewable month"""
        return await self._call_operation('latestRenewableMonth', {'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_reservoir_obs(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeReservoirObsData | APIResponse:
        """Describe reservoir obs"""
        return await self._call_operation('describeReservoirObs', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def history_reservoir_obs(self, *, county: str | _Missing=MISSING, site: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.ReservoirObs] | APIResponse:
        """History reservoir obs"""
        return await self._call_operation('historyReservoirObs', {'county': county, 'site': site, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_reservoir_obs(self, *, county: str | _Missing=MISSING, site: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.ReservoirObs] | APIResponse:
        """Latest reservoir obs"""
        return await self._call_operation('latestReservoirObs', {'county': county, 'site': site, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def sites_reservoir_obs(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.ReservoirObsSite] | APIResponse:
        """Sites reservoir obs"""
        return await self._call_operation('sitesReservoirObs', {'county': county, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_river_level(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeRiverLevelData | APIResponse:
        """Describe river level"""
        return await self._call_operation('describeRiverLevel', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def history_river_level(self, *, county: str | _Missing=MISSING, site: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.RiverLevel] | APIResponse:
        """History river level"""
        return await self._call_operation('historyRiverLevel', {'county': county, 'site': site, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_river_level(self, *, county: str | _Missing=MISSING, site: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.RiverLevel] | APIResponse:
        """Latest river level"""
        return await self._call_operation('latestRiverLevel', {'county': county, 'site': site, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def sites_river_level(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.RiverLevelSite] | APIResponse:
        """Sites river level"""
        return await self._call_operation('sitesRiverLevel', {'county': county, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_river_quality(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeRiverQualityData | APIResponse:
        """Describe river quality"""
        return await self._call_operation('describeRiverQuality', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def history_river_quality(self, *, county: str | _Missing=MISSING, site: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.RiverQuality] | APIResponse:
        """History river quality"""
        return await self._call_operation('historyRiverQuality', {'county': county, 'site': site, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_river_quality(self, *, county: str | _Missing=MISSING, site: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.RiverQuality] | APIResponse:
        """Latest river quality"""
        return await self._call_operation('latestRiverQuality', {'county': county, 'site': site, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def sites_river_quality(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.RiverQualitySite] | APIResponse:
        """Sites river quality"""
        return await self._call_operation('sitesRiverQuality', {'county': county, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_satellite_image(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeSatelliteImageData | APIResponse:
        """Describe satellite image"""
        return await self._call_operation('describeSatelliteImage', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def history_satellite_image(self, *, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.SatelliteImage] | APIResponse:
        """History satellite image"""
        return await self._call_operation('historySatelliteImage', {'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_satellite_image(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.SatelliteImage] | APIResponse:
        """Latest satellite image"""
        return await self._call_operation('latestSatelliteImage', {'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_school(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeSchoolData | APIResponse:
        """Describe school"""
        return await self._call_operation('describeSchool', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_school(self, *, county: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.School] | APIResponse:
        """Latest school"""
        return await self._call_operation('latestSchool', {'county': county, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_school_students(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeSchoolStudentsData | APIResponse:
        """Describe school students"""
        return await self._call_operation('describeSchoolStudents', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def history_school_students(self, *, county: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.SchoolStudents] | APIResponse:
        """History school students"""
        return await self._call_operation('historySchoolStudents', {'county': county, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_school_students(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.SchoolStudents] | APIResponse:
        """Latest school students"""
        return await self._call_operation('latestSchoolStudents', {'county': county, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_self_pay_item(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeSelfPayItemData | APIResponse:
        """Describe self pay item"""
        return await self._call_operation('describeSelfPayItem', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_self_pay_item(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.SelfPayItem] | APIResponse:
        """Latest self pay item"""
        return await self._call_operation('latestSelfPayItem', {'county': county, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_shelter(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeShelterData | APIResponse:
        """Describe shelter"""
        return await self._call_operation('describeShelter', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_shelter(self, *, county: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.Shelter] | APIResponse:
        """Latest shelter"""
        return await self._call_operation('latestShelter', {'county': county, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_shelter_animal(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeShelterAnimalData | APIResponse:
        """Describe shelter animal"""
        return await self._call_operation('describeShelterAnimal', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_shelter_animal(self, *, county: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.ShelterAnimal] | APIResponse:
        """Latest shelter animal"""
        return await self._call_operation('latestShelterAnimal', {'county': county, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_shelter_report(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeShelterReportData | APIResponse:
        """Describe shelter report"""
        return await self._call_operation('describeShelterReport', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def history_shelter_report(self, *, county: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.ShelterReport] | APIResponse:
        """History shelter report"""
        return await self._call_operation('historyShelterReport', {'county': county, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_shelter_report(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.ShelterReport] | APIResponse:
        """Latest shelter report"""
        return await self._call_operation('latestShelterReport', {'county': county, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_shelter_stats(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeShelterStatsData | APIResponse:
        """Describe shelter stats"""
        return await self._call_operation('describeShelterStats', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def history_shelter_stats(self, *, county: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.ShelterStats] | APIResponse:
        """History shelter stats"""
        return await self._call_operation('historyShelterStats', {'county': county, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_shelter_stats(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.ShelterStats] | APIResponse:
        """Latest shelter stats"""
        return await self._call_operation('latestShelterStats', {'county': county, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_sports_venue(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeSportsVenueData | APIResponse:
        """Describe sports venue"""
        return await self._call_operation('describeSportsVenue', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_sports_venue(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.SportsVenue] | APIResponse:
        """Latest sports venue"""
        return await self._call_operation('latestSportsVenue', {'county': county, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_sun_moon(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeSunMoonData | APIResponse:
        """Describe sun moon"""
        return await self._call_operation('describeSunMoon', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def history_sun_moon(self, *, county: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.SunMoon] | APIResponse:
        """History sun moon"""
        return await self._call_operation('historySunMoon', {'county': county, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_sun_moon(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.SunMoon] | APIResponse:
        """Latest sun moon"""
        return await self._call_operation('latestSunMoon', {'county': county, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_tax_revenue(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeTaxRevenueData | APIResponse:
        """Describe tax revenue"""
        return await self._call_operation('describeTaxRevenue', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_tax_revenue(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.TaxRevenue] | APIResponse:
        """Latest tax revenue"""
        return await self._call_operation('latestTaxRevenue', {'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_tide_forecast(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeTideForecastData | APIResponse:
        """Describe tide forecast"""
        return await self._call_operation('describeTideForecast', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_tide_forecast(self, *, county: str | _Missing=MISSING, site: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.TideForecastNow] | APIResponse:
        """Latest tide forecast"""
        return await self._call_operation('latestTideForecast', {'county': county, 'site': site, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def sites_tide_forecast(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.TideForecastSite] | APIResponse:
        """Sites tide forecast"""
        return await self._call_operation('sitesTideForecast', {'county': county, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_tourism_attraction(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeTourismAttractionData | APIResponse:
        """Describe tourism attraction"""
        return await self._call_operation('describeTourismAttraction', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_tourism_attraction(self, *, county: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.TourismAttraction] | APIResponse:
        """Latest tourism attraction"""
        return await self._call_operation('latestTourismAttraction', {'county': county, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_tourism_hotel(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeTourismHotelData | APIResponse:
        """Describe tourism hotel"""
        return await self._call_operation('describeTourismHotel', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_tourism_hotel(self, *, county: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.TourismHotel] | APIResponse:
        """Latest tourism hotel"""
        return await self._call_operation('latestTourismHotel', {'county': county, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_town_forecast(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeTownForecastData | APIResponse:
        """Describe town forecast"""
        return await self._call_operation('describeTownForecast', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_town_forecast(self, *, county: str | _Missing=MISSING, site: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.TownForecastNow] | APIResponse:
        """Latest town forecast"""
        return await self._call_operation('latestTownForecast', {'county': county, 'site': site, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def sites_town_forecast(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.TownForecastSite] | APIResponse:
        """Sites town forecast"""
        return await self._call_operation('sitesTownForecast', {'county': county, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_town_forecast_week(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeTownForecastWeekData | APIResponse:
        """Describe town forecast week"""
        return await self._call_operation('describeTownForecastWeek', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_town_forecast_week(self, *, county: str | _Missing=MISSING, site: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.TownForecastWeekNow] | APIResponse:
        """Latest town forecast week"""
        return await self._call_operation('latestTownForecastWeek', {'county': county, 'site': site, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def sites_town_forecast_week(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.TownForecastWeekSite] | APIResponse:
        """Sites town forecast week"""
        return await self._call_operation('sitesTownForecastWeek', {'county': county, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_tra_live(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeTraLiveData | APIResponse:
        """Describe tra live"""
        return await self._call_operation('describeTraLive', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def history_tra_live(self, *, site: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.TraLive] | APIResponse:
        """History tra live"""
        return await self._call_operation('historyTraLive', {'site': site, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_tra_live(self, *, site: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.TraLiveNow] | APIResponse:
        """Latest tra live"""
        return await self._call_operation('latestTraLive', {'site': site, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def sites_tra_live(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.TraLiveSite] | APIResponse:
        """Sites tra live"""
        return await self._call_operation('sitesTraLive', {'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_trade(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeTradeData | APIResponse:
        """Describe trade"""
        return await self._call_operation('describeTrade', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_trade(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.Trade] | APIResponse:
        """Latest trade"""
        return await self._call_operation('latestTrade', {'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_traffic_accident(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeTrafficAccidentData | APIResponse:
        """Describe traffic accident"""
        return await self._call_operation('describeTrafficAccident', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def history_traffic_accident(self, *, county: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.TrafficAccident] | APIResponse:
        """History traffic accident"""
        return await self._call_operation('historyTrafficAccident', {'county': county, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_traffic_accident(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.TrafficAccident] | APIResponse:
        """Latest traffic accident"""
        return await self._call_operation('latestTrafficAccident', {'county': county, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_tsunami(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeTsunamiData | APIResponse:
        """Describe tsunami"""
        return await self._call_operation('describeTsunami', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def history_tsunami(self, *, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.Tsunami] | APIResponse:
        """History tsunami"""
        return await self._call_operation('historyTsunami', {'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_tsunami(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.Tsunami] | APIResponse:
        """Latest tsunami"""
        return await self._call_operation('latestTsunami', {'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_typhoon_track(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeTyphoonTrackData | APIResponse:
        """Describe typhoon track"""
        return await self._call_operation('describeTyphoonTrack', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def history_typhoon_track(self, *, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.TyphoonTrack] | APIResponse:
        """History typhoon track"""
        return await self._call_operation('historyTyphoonTrack', {'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_typhoon_track(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.TyphoonTrack] | APIResponse:
        """Latest typhoon track"""
        return await self._call_operation('latestTyphoonTrack', {'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_typhoon_warning(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeTyphoonWarningData | APIResponse:
        """Describe typhoon warning"""
        return await self._call_operation('describeTyphoonWarning', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def history_typhoon_warning(self, *, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.TyphoonWarning] | APIResponse:
        """History typhoon warning"""
        return await self._call_operation('historyTyphoonWarning', {'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_typhoon_warning(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.TyphoonWarning] | APIResponse:
        """Latest typhoon warning"""
        return await self._call_operation('latestTyphoonWarning', {'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_unemp_county(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeUnempCountyData | APIResponse:
        """Describe unemp county"""
        return await self._call_operation('describeUnempCounty', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_unemp_county(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.UnempCounty] | APIResponse:
        """Latest unemp county"""
        return await self._call_operation('latestUnempCounty', {'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_uv_obs(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeUvObsData | APIResponse:
        """Describe uv obs"""
        return await self._call_operation('describeUvObs', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def history_uv_obs(self, *, county: str | _Missing=MISSING, site: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.UvObs] | APIResponse:
        """History uv obs"""
        return await self._call_operation('historyUvObs', {'county': county, 'site': site, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_uv_obs(self, *, county: str | _Missing=MISSING, site: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.UvObs] | APIResponse:
        """Latest uv obs"""
        return await self._call_operation('latestUvObs', {'county': county, 'site': site, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def sites_uv_obs(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.UvObsSite] | APIResponse:
        """Sites uv obs"""
        return await self._call_operation('sitesUvObs', {'county': county, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_visitor_arrival(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeVisitorArrivalData | APIResponse:
        """Describe visitor arrival"""
        return await self._call_operation('describeVisitorArrival', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_visitor_arrival(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.VisitorArrival] | APIResponse:
        """Latest visitor arrival"""
        return await self._call_operation('latestVisitorArrival', {'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_vital_month(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeVitalMonthData | APIResponse:
        """Describe vital month"""
        return await self._call_operation('describeVitalMonth', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def history_vital_month(self, *, county: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.VitalMonth] | APIResponse:
        """History vital month"""
        return await self._call_operation('historyVitalMonth', {'county': county, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_vital_month(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.VitalMonth] | APIResponse:
        """Latest vital month"""
        return await self._call_operation('latestVitalMonth', {'county': county, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_wage_month(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeWageMonthData | APIResponse:
        """Describe wage month"""
        return await self._call_operation('describeWageMonth', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_wage_month(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.WageMonth] | APIResponse:
        """Latest wage month"""
        return await self._call_operation('latestWageMonth', {'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_waste(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeWasteData | APIResponse:
        """Describe waste"""
        return await self._call_operation('describeWaste', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def history_waste(self, *, county: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.Waste] | APIResponse:
        """History waste"""
        return await self._call_operation('historyWaste', {'county': county, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_waste(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.Waste] | APIResponse:
        """Latest waste"""
        return await self._call_operation('latestWaste', {'county': county, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_water_outage(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeWaterOutageData | APIResponse:
        """Describe water outage"""
        return await self._call_operation('describeWaterOutage', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def history_water_outage(self, *, county: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.WaterOutage] | APIResponse:
        """History water outage"""
        return await self._call_operation('historyWaterOutage', {'county': county, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_water_outage(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.WaterOutage] | APIResponse:
        """Latest water outage"""
        return await self._call_operation('latestWaterOutage', {'county': county, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_water_outage_taipei(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeWaterOutageTaipeiData | APIResponse:
        """Describe water outage taipei"""
        return await self._call_operation('describeWaterOutageTaipei', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def history_water_outage_taipei(self, *, county: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.WaterOutageTaipei] | APIResponse:
        """History water outage taipei"""
        return await self._call_operation('historyWaterOutageTaipei', {'county': county, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_water_outage_taipei(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.WaterOutageTaipei] | APIResponse:
        """Latest water outage taipei"""
        return await self._call_operation('latestWaterOutageTaipei', {'county': county, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_weather_advisory(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeWeatherAdvisoryData | APIResponse:
        """Describe weather advisory"""
        return await self._call_operation('describeWeatherAdvisory', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def history_weather_advisory(self, *, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.WeatherAdvisory] | APIResponse:
        """History weather advisory"""
        return await self._call_operation('historyWeatherAdvisory', {'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_weather_advisory(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.WeatherAdvisory] | APIResponse:
        """Latest weather advisory"""
        return await self._call_operation('latestWeatherAdvisory', {'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_weather_obs(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeWeatherObsData | APIResponse:
        """Describe weather obs"""
        return await self._call_operation('describeWeatherObs', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def history_weather_obs(self, *, county: str | _Missing=MISSING, site: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.WeatherObs] | APIResponse:
        """History weather obs"""
        return await self._call_operation('historyWeatherObs', {'county': county, 'site': site, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_weather_obs(self, *, county: str | _Missing=MISSING, site: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.WeatherObs] | APIResponse:
        """Latest weather obs"""
        return await self._call_operation('latestWeatherObs', {'county': county, 'site': site, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def sites_weather_obs(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.WeatherObsSite] | APIResponse:
        """Sites weather obs"""
        return await self._call_operation('sitesWeatherObs', {'county': county, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_weather_warning(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeWeatherWarningData | APIResponse:
        """Describe weather warning"""
        return await self._call_operation('describeWeatherWarning', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def history_weather_warning(self, *, county: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.WeatherWarning] | APIResponse:
        """History weather warning"""
        return await self._call_operation('historyWeatherWarning', {'county': county, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_weather_warning(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.WeatherWarning] | APIResponse:
        """Latest weather warning"""
        return await self._call_operation('latestWeatherWarning', {'county': county, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_welfare_facility(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeWelfareFacilityData | APIResponse:
        """Describe welfare facility"""
        return await self._call_operation('describeWelfareFacility', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_welfare_facility(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.WelfareFacility] | APIResponse:
        """Latest welfare facility"""
        return await self._call_operation('latestWelfareFacility', {'county': county, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_wind_layer(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeWindLayerData | APIResponse:
        """Describe wind layer"""
        return await self._call_operation('describeWindLayer', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def history_wind_layer(self, *, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.WindLayer] | APIResponse:
        """History wind layer"""
        return await self._call_operation('historyWindLayer', {'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_wind_layer(self, *, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.WindLayer] | APIResponse:
        """Latest wind layer"""
        return await self._call_operation('latestWindLayer', {'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def describe_work_closure(self, *, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> models.DescribeWorkClosureData | APIResponse:
        """Describe work closure"""
        return await self._call_operation('describeWorkClosure', {'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def history_work_closure(self, *, county: str | _Missing=MISSING, from_: str | _Missing=MISSING, to: str | _Missing=MISSING, cursor: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.WorkClosure] | APIResponse:
        """History work closure"""
        return await self._call_operation('historyWorkClosure', {'county': county, 'from': from_, 'to': to, 'cursor': cursor, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def latest_work_closure(self, *, county: str | _Missing=MISSING, format: Literal['json', 'csv'] | _Missing=MISSING, if_none_match: str | _Missing=MISSING, detailed: bool = False, **request_options: Any) -> list[models.WorkClosure] | APIResponse:
        """Latest work closure"""
        return await self._call_operation('latestWorkClosure', {'county': county, 'format': format, 'If-None-Match': if_none_match}, body=MISSING, detailed=detailed, **request_options)

    async def download_index_aqi_forecast(self, *, detailed: bool = False, **request_options: Any) -> models.DownloadIndex | APIResponse:
        """Download index aqi forecast"""
        return await self._call_operation('downloadIndexAqiForecast', {}, body=MISSING, detailed=detailed, **request_options)

    async def download_aqi_forecast(self, *, month: str, detailed: bool = False, **request_options: Any) -> Any | APIResponse:
        """Download aqi forecast"""
        return await self._call_operation('downloadAqiForecast', {'month': month}, body=MISSING, detailed=detailed, **request_options)

    async def download_index_aqi_obs(self, *, detailed: bool = False, **request_options: Any) -> models.DownloadIndex | APIResponse:
        """Download index aqi obs"""
        return await self._call_operation('downloadIndexAqiObs', {}, body=MISSING, detailed=detailed, **request_options)

    async def download_aqi_obs(self, *, month: str, detailed: bool = False, **request_options: Any) -> Any | APIResponse:
        """Download aqi obs"""
        return await self._call_operation('downloadAqiObs', {'month': month}, body=MISSING, detailed=detailed, **request_options)

    async def download_index_bike_availability(self, *, detailed: bool = False, **request_options: Any) -> models.DownloadIndex | APIResponse:
        """Download index bike availability"""
        return await self._call_operation('downloadIndexBikeAvailability', {}, body=MISSING, detailed=detailed, **request_options)

    async def download_bike_availability(self, *, month: str, detailed: bool = False, **request_options: Any) -> Any | APIResponse:
        """Download bike availability"""
        return await self._call_operation('downloadBikeAvailability', {'month': month}, body=MISSING, detailed=detailed, **request_options)

    async def download_index_climate(self, *, detailed: bool = False, **request_options: Any) -> models.DownloadIndex | APIResponse:
        """Download index climate"""
        return await self._call_operation('downloadIndexClimate', {}, body=MISSING, detailed=detailed, **request_options)

    async def download_climate(self, *, month: str, detailed: bool = False, **request_options: Any) -> Any | APIResponse:
        """Download climate"""
        return await self._call_operation('downloadClimate', {'month': month}, body=MISSING, detailed=detailed, **request_options)

    async def download_index_county_forecast(self, *, detailed: bool = False, **request_options: Any) -> models.DownloadIndex | APIResponse:
        """Download index county forecast"""
        return await self._call_operation('downloadIndexCountyForecast', {}, body=MISSING, detailed=detailed, **request_options)

    async def download_county_forecast(self, *, month: str, detailed: bool = False, **request_options: Any) -> Any | APIResponse:
        """Download county forecast"""
        return await self._call_operation('downloadCountyForecast', {'month': month}, body=MISSING, detailed=detailed, **request_options)

    async def download_index_crime_month(self, *, detailed: bool = False, **request_options: Any) -> models.DownloadIndex | APIResponse:
        """Download index crime month"""
        return await self._call_operation('downloadIndexCrimeMonth', {}, body=MISSING, detailed=detailed, **request_options)

    async def download_crime_month(self, *, month: str, detailed: bool = False, **request_options: Any) -> Any | APIResponse:
        """Download crime month"""
        return await self._call_operation('downloadCrimeMonth', {'month': month}, body=MISSING, detailed=detailed, **request_options)

    async def download_index_debris_alert(self, *, detailed: bool = False, **request_options: Any) -> models.DownloadIndex | APIResponse:
        """Download index debris alert"""
        return await self._call_operation('downloadIndexDebrisAlert', {}, body=MISSING, detailed=detailed, **request_options)

    async def download_debris_alert(self, *, month: str, detailed: bool = False, **request_options: Any) -> Any | APIResponse:
        """Download debris alert"""
        return await self._call_operation('downloadDebrisAlert', {'month': month}, body=MISSING, detailed=detailed, **request_options)

    async def download_index_dengue_daily(self, *, detailed: bool = False, **request_options: Any) -> models.DownloadIndex | APIResponse:
        """Download index dengue daily"""
        return await self._call_operation('downloadIndexDengueDaily', {}, body=MISSING, detailed=detailed, **request_options)

    async def download_dengue_daily(self, *, month: str, detailed: bool = False, **request_options: Any) -> Any | APIResponse:
        """Download dengue daily"""
        return await self._call_operation('downloadDengueDaily', {'month': month}, body=MISSING, detailed=detailed, **request_options)

    async def download_index_disaster_alert(self, *, detailed: bool = False, **request_options: Any) -> models.DownloadIndex | APIResponse:
        """Download index disaster alert"""
        return await self._call_operation('downloadIndexDisasterAlert', {}, body=MISSING, detailed=detailed, **request_options)

    async def download_disaster_alert(self, *, month: str, detailed: bool = False, **request_options: Any) -> Any | APIResponse:
        """Download disaster alert"""
        return await self._call_operation('downloadDisasterAlert', {'month': month}, body=MISSING, detailed=detailed, **request_options)

    async def download_index_earthquake(self, *, detailed: bool = False, **request_options: Any) -> models.DownloadIndex | APIResponse:
        """Download index earthquake"""
        return await self._call_operation('downloadIndexEarthquake', {}, body=MISSING, detailed=detailed, **request_options)

    async def download_earthquake(self, *, month: str, detailed: bool = False, **request_options: Any) -> Any | APIResponse:
        """Download earthquake"""
        return await self._call_operation('downloadEarthquake', {'month': month}, body=MISSING, detailed=detailed, **request_options)

    async def download_index_earthquake_local(self, *, detailed: bool = False, **request_options: Any) -> models.DownloadIndex | APIResponse:
        """Download index earthquake local"""
        return await self._call_operation('downloadIndexEarthquakeLocal', {}, body=MISSING, detailed=detailed, **request_options)

    async def download_earthquake_local(self, *, month: str, detailed: bool = False, **request_options: Any) -> Any | APIResponse:
        """Download earthquake local"""
        return await self._call_operation('downloadEarthquakeLocal', {'month': month}, body=MISSING, detailed=detailed, **request_options)

    async def download_index_econ_indicator(self, *, detailed: bool = False, **request_options: Any) -> models.DownloadIndex | APIResponse:
        """Download index econ indicator"""
        return await self._call_operation('downloadIndexEconIndicator', {}, body=MISSING, detailed=detailed, **request_options)

    async def download_econ_indicator(self, *, month: str, detailed: bool = False, **request_options: Any) -> Any | APIResponse:
        """Download econ indicator"""
        return await self._call_operation('downloadEconIndicator', {'month': month}, body=MISSING, detailed=detailed, **request_options)

    async def download_index_ev_live(self, *, detailed: bool = False, **request_options: Any) -> models.DownloadIndex | APIResponse:
        """Download index ev live"""
        return await self._call_operation('downloadIndexEvLive', {}, body=MISSING, detailed=detailed, **request_options)

    async def download_ev_live(self, *, month: str, detailed: bool = False, **request_options: Any) -> Any | APIResponse:
        """Download ev live"""
        return await self._call_operation('downloadEvLive', {'month': month}, body=MISSING, detailed=detailed, **request_options)

    async def download_index_farm_price(self, *, detailed: bool = False, **request_options: Any) -> models.DownloadIndex | APIResponse:
        """Download index farm price"""
        return await self._call_operation('downloadIndexFarmPrice', {}, body=MISSING, detailed=detailed, **request_options)

    async def download_farm_price(self, *, month: str, detailed: bool = False, **request_options: Any) -> Any | APIResponse:
        """Download farm price"""
        return await self._call_operation('downloadFarmPrice', {'month': month}, body=MISSING, detailed=detailed, **request_options)

    async def download_index_fire_incident(self, *, detailed: bool = False, **request_options: Any) -> models.DownloadIndex | APIResponse:
        """Download index fire incident"""
        return await self._call_operation('downloadIndexFireIncident', {}, body=MISSING, detailed=detailed, **request_options)

    async def download_fire_incident(self, *, month: str, detailed: bool = False, **request_options: Any) -> Any | APIResponse:
        """Download fire incident"""
        return await self._call_operation('downloadFireIncident', {'month': month}, body=MISSING, detailed=detailed, **request_options)

    async def download_index_flight(self, *, detailed: bool = False, **request_options: Any) -> models.DownloadIndex | APIResponse:
        """Download index flight"""
        return await self._call_operation('downloadIndexFlight', {}, body=MISSING, detailed=detailed, **request_options)

    async def download_flight(self, *, month: str, detailed: bool = False, **request_options: Any) -> Any | APIResponse:
        """Download flight"""
        return await self._call_operation('downloadFlight', {'month': month}, body=MISSING, detailed=detailed, **request_options)

    async def download_index_flood_sensor(self, *, detailed: bool = False, **request_options: Any) -> models.DownloadIndex | APIResponse:
        """Download index flood sensor"""
        return await self._call_operation('downloadIndexFloodSensor', {}, body=MISSING, detailed=detailed, **request_options)

    async def download_flood_sensor(self, *, month: str, detailed: bool = False, **request_options: Any) -> Any | APIResponse:
        """Download flood sensor"""
        return await self._call_operation('downloadFloodSensor', {'month': month}, body=MISSING, detailed=detailed, **request_options)

    async def download_index_food_rejection(self, *, detailed: bool = False, **request_options: Any) -> models.DownloadIndex | APIResponse:
        """Download index food rejection"""
        return await self._call_operation('downloadIndexFoodRejection', {}, body=MISSING, detailed=detailed, **request_options)

    async def download_food_rejection(self, *, month: str, detailed: bool = False, **request_options: Any) -> Any | APIResponse:
        """Download food rejection"""
        return await self._call_operation('downloadFoodRejection', {'month': month}, body=MISSING, detailed=detailed, **request_options)

    async def download_index_foreign_resident(self, *, detailed: bool = False, **request_options: Any) -> models.DownloadIndex | APIResponse:
        """Download index foreign resident"""
        return await self._call_operation('downloadIndexForeignResident', {}, body=MISSING, detailed=detailed, **request_options)

    async def download_foreign_resident(self, *, month: str, detailed: bool = False, **request_options: Any) -> Any | APIResponse:
        """Download foreign resident"""
        return await self._call_operation('downloadForeignResident', {'month': month}, body=MISSING, detailed=detailed, **request_options)

    async def download_index_freeway_traffic(self, *, detailed: bool = False, **request_options: Any) -> models.DownloadIndex | APIResponse:
        """Download index freeway traffic"""
        return await self._call_operation('downloadIndexFreewayTraffic', {}, body=MISSING, detailed=detailed, **request_options)

    async def download_freeway_traffic(self, *, month: str, detailed: bool = False, **request_options: Any) -> Any | APIResponse:
        """Download freeway traffic"""
        return await self._call_operation('downloadFreewayTraffic', {'month': month}, body=MISSING, detailed=detailed, **request_options)

    async def download_index_fuel_price(self, *, detailed: bool = False, **request_options: Any) -> models.DownloadIndex | APIResponse:
        """Download index fuel price"""
        return await self._call_operation('downloadIndexFuelPrice', {}, body=MISSING, detailed=detailed, **request_options)

    async def download_fuel_price(self, *, month: str, detailed: bool = False, **request_options: Any) -> Any | APIResponse:
        """Download fuel price"""
        return await self._call_operation('downloadFuelPrice', {'month': month}, body=MISSING, detailed=detailed, **request_options)

    async def download_index_hog_trade(self, *, detailed: bool = False, **request_options: Any) -> models.DownloadIndex | APIResponse:
        """Download index hog trade"""
        return await self._call_operation('downloadIndexHogTrade', {}, body=MISSING, detailed=detailed, **request_options)

    async def download_hog_trade(self, *, month: str, detailed: bool = False, **request_options: Any) -> Any | APIResponse:
        """Download hog trade"""
        return await self._call_operation('downloadHogTrade', {'month': month}, body=MISSING, detailed=detailed, **request_options)

    async def download_index_income_town(self, *, detailed: bool = False, **request_options: Any) -> models.DownloadIndex | APIResponse:
        """Download index income town"""
        return await self._call_operation('downloadIndexIncomeTown', {}, body=MISSING, detailed=detailed, **request_options)

    async def download_income_town(self, *, month: str, detailed: bool = False, **request_options: Any) -> Any | APIResponse:
        """Download income town"""
        return await self._call_operation('downloadIncomeTown', {'month': month}, body=MISSING, detailed=detailed, **request_options)

    async def download_index_marine_obs(self, *, detailed: bool = False, **request_options: Any) -> models.DownloadIndex | APIResponse:
        """Download index marine obs"""
        return await self._call_operation('downloadIndexMarineObs', {}, body=MISSING, detailed=detailed, **request_options)

    async def download_marine_obs(self, *, month: str, detailed: bool = False, **request_options: Any) -> Any | APIResponse:
        """Download marine obs"""
        return await self._call_operation('downloadMarineObs', {'month': month}, body=MISSING, detailed=detailed, **request_options)

    async def download_index_nhi_visit(self, *, detailed: bool = False, **request_options: Any) -> models.DownloadIndex | APIResponse:
        """Download index nhi visit"""
        return await self._call_operation('downloadIndexNhiVisit', {}, body=MISSING, detailed=detailed, **request_options)

    async def download_nhi_visit(self, *, month: str, detailed: bool = False, **request_options: Any) -> Any | APIResponse:
        """Download nhi visit"""
        return await self._call_operation('downloadNhiVisit', {'month': month}, body=MISSING, detailed=detailed, **request_options)

    async def download_index_population_year(self, *, detailed: bool = False, **request_options: Any) -> models.DownloadIndex | APIResponse:
        """Download index population year"""
        return await self._call_operation('downloadIndexPopulationYear', {}, body=MISSING, detailed=detailed, **request_options)

    async def download_population_year(self, *, month: str, detailed: bool = False, **request_options: Any) -> Any | APIResponse:
        """Download population year"""
        return await self._call_operation('downloadPopulationYear', {'month': month}, body=MISSING, detailed=detailed, **request_options)

    async def download_index_poultry_price(self, *, detailed: bool = False, **request_options: Any) -> models.DownloadIndex | APIResponse:
        """Download index poultry price"""
        return await self._call_operation('downloadIndexPoultryPrice', {}, body=MISSING, detailed=detailed, **request_options)

    async def download_poultry_price(self, *, month: str, detailed: bool = False, **request_options: Any) -> Any | APIResponse:
        """Download poultry price"""
        return await self._call_operation('downloadPoultryPrice', {'month': month}, body=MISSING, detailed=detailed, **request_options)

    async def download_index_power_gen(self, *, detailed: bool = False, **request_options: Any) -> models.DownloadIndex | APIResponse:
        """Download index power gen"""
        return await self._call_operation('downloadIndexPowerGen', {}, body=MISSING, detailed=detailed, **request_options)

    async def download_power_gen(self, *, month: str, detailed: bool = False, **request_options: Any) -> Any | APIResponse:
        """Download power gen"""
        return await self._call_operation('downloadPowerGen', {'month': month}, body=MISSING, detailed=detailed, **request_options)

    async def download_index_power_load(self, *, detailed: bool = False, **request_options: Any) -> models.DownloadIndex | APIResponse:
        """Download index power load"""
        return await self._call_operation('downloadIndexPowerLoad', {}, body=MISSING, detailed=detailed, **request_options)

    async def download_power_load(self, *, month: str, detailed: bool = False, **request_options: Any) -> Any | APIResponse:
        """Download power load"""
        return await self._call_operation('downloadPowerLoad', {'month': month}, body=MISSING, detailed=detailed, **request_options)

    async def download_index_power_outage(self, *, detailed: bool = False, **request_options: Any) -> models.DownloadIndex | APIResponse:
        """Download index power outage"""
        return await self._call_operation('downloadIndexPowerOutage', {}, body=MISSING, detailed=detailed, **request_options)

    async def download_power_outage(self, *, month: str, detailed: bool = False, **request_options: Any) -> Any | APIResponse:
        """Download power outage"""
        return await self._call_operation('downloadPowerOutage', {'month': month}, body=MISSING, detailed=detailed, **request_options)

    async def download_index_power_peak_daily(self, *, detailed: bool = False, **request_options: Any) -> models.DownloadIndex | APIResponse:
        """Download index power peak daily"""
        return await self._call_operation('downloadIndexPowerPeakDaily', {}, body=MISSING, detailed=detailed, **request_options)

    async def download_power_peak_daily(self, *, month: str, detailed: bool = False, **request_options: Any) -> Any | APIResponse:
        """Download power peak daily"""
        return await self._call_operation('downloadPowerPeakDaily', {'month': month}, body=MISSING, detailed=detailed, **request_options)

    async def download_index_power_region(self, *, detailed: bool = False, **request_options: Any) -> models.DownloadIndex | APIResponse:
        """Download index power region"""
        return await self._call_operation('downloadIndexPowerRegion', {}, body=MISSING, detailed=detailed, **request_options)

    async def download_power_region(self, *, month: str, detailed: bool = False, **request_options: Any) -> Any | APIResponse:
        """Download power region"""
        return await self._call_operation('downloadPowerRegion', {'month': month}, body=MISSING, detailed=detailed, **request_options)

    async def download_index_power_sales(self, *, detailed: bool = False, **request_options: Any) -> models.DownloadIndex | APIResponse:
        """Download index power sales"""
        return await self._call_operation('downloadIndexPowerSales', {}, body=MISSING, detailed=detailed, **request_options)

    async def download_power_sales(self, *, month: str, detailed: bool = False, **request_options: Any) -> Any | APIResponse:
        """Download power sales"""
        return await self._call_operation('downloadPowerSales', {'month': month}, body=MISSING, detailed=detailed, **request_options)

    async def download_index_power_supply_daily(self, *, detailed: bool = False, **request_options: Any) -> models.DownloadIndex | APIResponse:
        """Download index power supply daily"""
        return await self._call_operation('downloadIndexPowerSupplyDaily', {}, body=MISSING, detailed=detailed, **request_options)

    async def download_power_supply_daily(self, *, month: str, detailed: bool = False, **request_options: Any) -> Any | APIResponse:
        """Download power supply daily"""
        return await self._call_operation('downloadPowerSupplyDaily', {'month': month}, body=MISSING, detailed=detailed, **request_options)

    async def download_index_power_supply_forecast(self, *, detailed: bool = False, **request_options: Any) -> models.DownloadIndex | APIResponse:
        """Download index power supply forecast"""
        return await self._call_operation('downloadIndexPowerSupplyForecast', {}, body=MISSING, detailed=detailed, **request_options)

    async def download_power_supply_forecast(self, *, month: str, detailed: bool = False, **request_options: Any) -> Any | APIResponse:
        """Download power supply forecast"""
        return await self._call_operation('downloadPowerSupplyForecast', {'month': month}, body=MISSING, detailed=detailed, **request_options)

    async def download_index_rail_alert(self, *, detailed: bool = False, **request_options: Any) -> models.DownloadIndex | APIResponse:
        """Download index rail alert"""
        return await self._call_operation('downloadIndexRailAlert', {}, body=MISSING, detailed=detailed, **request_options)

    async def download_rail_alert(self, *, month: str, detailed: bool = False, **request_options: Any) -> Any | APIResponse:
        """Download rail alert"""
        return await self._call_operation('downloadRailAlert', {'month': month}, body=MISSING, detailed=detailed, **request_options)

    async def download_index_rain_obs(self, *, detailed: bool = False, **request_options: Any) -> models.DownloadIndex | APIResponse:
        """Download index rain obs"""
        return await self._call_operation('downloadIndexRainObs', {}, body=MISSING, detailed=detailed, **request_options)

    async def download_rain_obs(self, *, month: str, detailed: bool = False, **request_options: Any) -> Any | APIResponse:
        """Download rain obs"""
        return await self._call_operation('downloadRainObs', {'month': month}, body=MISSING, detailed=detailed, **request_options)

    async def download_index_real_estate(self, *, detailed: bool = False, **request_options: Any) -> models.DownloadIndex | APIResponse:
        """Download index real estate"""
        return await self._call_operation('downloadIndexRealEstate', {}, body=MISSING, detailed=detailed, **request_options)

    async def download_real_estate(self, *, month: str, detailed: bool = False, **request_options: Any) -> Any | APIResponse:
        """Download real estate"""
        return await self._call_operation('downloadRealEstate', {'month': month}, body=MISSING, detailed=detailed, **request_options)

    async def download_index_renewable_month(self, *, detailed: bool = False, **request_options: Any) -> models.DownloadIndex | APIResponse:
        """Download index renewable month"""
        return await self._call_operation('downloadIndexRenewableMonth', {}, body=MISSING, detailed=detailed, **request_options)

    async def download_renewable_month(self, *, month: str, detailed: bool = False, **request_options: Any) -> Any | APIResponse:
        """Download renewable month"""
        return await self._call_operation('downloadRenewableMonth', {'month': month}, body=MISSING, detailed=detailed, **request_options)

    async def download_index_reservoir_obs(self, *, detailed: bool = False, **request_options: Any) -> models.DownloadIndex | APIResponse:
        """Download index reservoir obs"""
        return await self._call_operation('downloadIndexReservoirObs', {}, body=MISSING, detailed=detailed, **request_options)

    async def download_reservoir_obs(self, *, month: str, detailed: bool = False, **request_options: Any) -> Any | APIResponse:
        """Download reservoir obs"""
        return await self._call_operation('downloadReservoirObs', {'month': month}, body=MISSING, detailed=detailed, **request_options)

    async def download_index_river_level(self, *, detailed: bool = False, **request_options: Any) -> models.DownloadIndex | APIResponse:
        """Download index river level"""
        return await self._call_operation('downloadIndexRiverLevel', {}, body=MISSING, detailed=detailed, **request_options)

    async def download_river_level(self, *, month: str, detailed: bool = False, **request_options: Any) -> Any | APIResponse:
        """Download river level"""
        return await self._call_operation('downloadRiverLevel', {'month': month}, body=MISSING, detailed=detailed, **request_options)

    async def download_index_river_quality(self, *, detailed: bool = False, **request_options: Any) -> models.DownloadIndex | APIResponse:
        """Download index river quality"""
        return await self._call_operation('downloadIndexRiverQuality', {}, body=MISSING, detailed=detailed, **request_options)

    async def download_river_quality(self, *, month: str, detailed: bool = False, **request_options: Any) -> Any | APIResponse:
        """Download river quality"""
        return await self._call_operation('downloadRiverQuality', {'month': month}, body=MISSING, detailed=detailed, **request_options)

    async def download_index_school_students(self, *, detailed: bool = False, **request_options: Any) -> models.DownloadIndex | APIResponse:
        """Download index school students"""
        return await self._call_operation('downloadIndexSchoolStudents', {}, body=MISSING, detailed=detailed, **request_options)

    async def download_school_students(self, *, month: str, detailed: bool = False, **request_options: Any) -> Any | APIResponse:
        """Download school students"""
        return await self._call_operation('downloadSchoolStudents', {'month': month}, body=MISSING, detailed=detailed, **request_options)

    async def download_index_shelter_report(self, *, detailed: bool = False, **request_options: Any) -> models.DownloadIndex | APIResponse:
        """Download index shelter report"""
        return await self._call_operation('downloadIndexShelterReport', {}, body=MISSING, detailed=detailed, **request_options)

    async def download_shelter_report(self, *, month: str, detailed: bool = False, **request_options: Any) -> Any | APIResponse:
        """Download shelter report"""
        return await self._call_operation('downloadShelterReport', {'month': month}, body=MISSING, detailed=detailed, **request_options)

    async def download_index_shelter_stats(self, *, detailed: bool = False, **request_options: Any) -> models.DownloadIndex | APIResponse:
        """Download index shelter stats"""
        return await self._call_operation('downloadIndexShelterStats', {}, body=MISSING, detailed=detailed, **request_options)

    async def download_shelter_stats(self, *, month: str, detailed: bool = False, **request_options: Any) -> Any | APIResponse:
        """Download shelter stats"""
        return await self._call_operation('downloadShelterStats', {'month': month}, body=MISSING, detailed=detailed, **request_options)

    async def download_index_sun_moon(self, *, detailed: bool = False, **request_options: Any) -> models.DownloadIndex | APIResponse:
        """Download index sun moon"""
        return await self._call_operation('downloadIndexSunMoon', {}, body=MISSING, detailed=detailed, **request_options)

    async def download_sun_moon(self, *, month: str, detailed: bool = False, **request_options: Any) -> Any | APIResponse:
        """Download sun moon"""
        return await self._call_operation('downloadSunMoon', {'month': month}, body=MISSING, detailed=detailed, **request_options)

    async def download_index_tra_live(self, *, detailed: bool = False, **request_options: Any) -> models.DownloadIndex | APIResponse:
        """Download index tra live"""
        return await self._call_operation('downloadIndexTraLive', {}, body=MISSING, detailed=detailed, **request_options)

    async def download_tra_live(self, *, month: str, detailed: bool = False, **request_options: Any) -> Any | APIResponse:
        """Download tra live"""
        return await self._call_operation('downloadTraLive', {'month': month}, body=MISSING, detailed=detailed, **request_options)

    async def download_index_traffic_accident(self, *, detailed: bool = False, **request_options: Any) -> models.DownloadIndex | APIResponse:
        """Download index traffic accident"""
        return await self._call_operation('downloadIndexTrafficAccident', {}, body=MISSING, detailed=detailed, **request_options)

    async def download_traffic_accident(self, *, month: str, detailed: bool = False, **request_options: Any) -> Any | APIResponse:
        """Download traffic accident"""
        return await self._call_operation('downloadTrafficAccident', {'month': month}, body=MISSING, detailed=detailed, **request_options)

    async def download_index_tsunami(self, *, detailed: bool = False, **request_options: Any) -> models.DownloadIndex | APIResponse:
        """Download index tsunami"""
        return await self._call_operation('downloadIndexTsunami', {}, body=MISSING, detailed=detailed, **request_options)

    async def download_tsunami(self, *, month: str, detailed: bool = False, **request_options: Any) -> Any | APIResponse:
        """Download tsunami"""
        return await self._call_operation('downloadTsunami', {'month': month}, body=MISSING, detailed=detailed, **request_options)

    async def download_index_typhoon_track(self, *, detailed: bool = False, **request_options: Any) -> models.DownloadIndex | APIResponse:
        """Download index typhoon track"""
        return await self._call_operation('downloadIndexTyphoonTrack', {}, body=MISSING, detailed=detailed, **request_options)

    async def download_typhoon_track(self, *, month: str, detailed: bool = False, **request_options: Any) -> Any | APIResponse:
        """Download typhoon track"""
        return await self._call_operation('downloadTyphoonTrack', {'month': month}, body=MISSING, detailed=detailed, **request_options)

    async def download_index_typhoon_warning(self, *, detailed: bool = False, **request_options: Any) -> models.DownloadIndex | APIResponse:
        """Download index typhoon warning"""
        return await self._call_operation('downloadIndexTyphoonWarning', {}, body=MISSING, detailed=detailed, **request_options)

    async def download_typhoon_warning(self, *, month: str, detailed: bool = False, **request_options: Any) -> Any | APIResponse:
        """Download typhoon warning"""
        return await self._call_operation('downloadTyphoonWarning', {'month': month}, body=MISSING, detailed=detailed, **request_options)

    async def download_index_uv_obs(self, *, detailed: bool = False, **request_options: Any) -> models.DownloadIndex | APIResponse:
        """Download index uv obs"""
        return await self._call_operation('downloadIndexUvObs', {}, body=MISSING, detailed=detailed, **request_options)

    async def download_uv_obs(self, *, month: str, detailed: bool = False, **request_options: Any) -> Any | APIResponse:
        """Download uv obs"""
        return await self._call_operation('downloadUvObs', {'month': month}, body=MISSING, detailed=detailed, **request_options)

    async def download_index_vital_month(self, *, detailed: bool = False, **request_options: Any) -> models.DownloadIndex | APIResponse:
        """Download index vital month"""
        return await self._call_operation('downloadIndexVitalMonth', {}, body=MISSING, detailed=detailed, **request_options)

    async def download_vital_month(self, *, month: str, detailed: bool = False, **request_options: Any) -> Any | APIResponse:
        """Download vital month"""
        return await self._call_operation('downloadVitalMonth', {'month': month}, body=MISSING, detailed=detailed, **request_options)

    async def download_index_waste(self, *, detailed: bool = False, **request_options: Any) -> models.DownloadIndex | APIResponse:
        """Download index waste"""
        return await self._call_operation('downloadIndexWaste', {}, body=MISSING, detailed=detailed, **request_options)

    async def download_waste(self, *, month: str, detailed: bool = False, **request_options: Any) -> Any | APIResponse:
        """Download waste"""
        return await self._call_operation('downloadWaste', {'month': month}, body=MISSING, detailed=detailed, **request_options)

    async def download_index_water_outage(self, *, detailed: bool = False, **request_options: Any) -> models.DownloadIndex | APIResponse:
        """Download index water outage"""
        return await self._call_operation('downloadIndexWaterOutage', {}, body=MISSING, detailed=detailed, **request_options)

    async def download_water_outage(self, *, month: str, detailed: bool = False, **request_options: Any) -> Any | APIResponse:
        """Download water outage"""
        return await self._call_operation('downloadWaterOutage', {'month': month}, body=MISSING, detailed=detailed, **request_options)

    async def download_index_water_outage_taipei(self, *, detailed: bool = False, **request_options: Any) -> models.DownloadIndex | APIResponse:
        """Download index water outage taipei"""
        return await self._call_operation('downloadIndexWaterOutageTaipei', {}, body=MISSING, detailed=detailed, **request_options)

    async def download_water_outage_taipei(self, *, month: str, detailed: bool = False, **request_options: Any) -> Any | APIResponse:
        """Download water outage taipei"""
        return await self._call_operation('downloadWaterOutageTaipei', {'month': month}, body=MISSING, detailed=detailed, **request_options)

    async def download_index_weather_advisory(self, *, detailed: bool = False, **request_options: Any) -> models.DownloadIndex | APIResponse:
        """Download index weather advisory"""
        return await self._call_operation('downloadIndexWeatherAdvisory', {}, body=MISSING, detailed=detailed, **request_options)

    async def download_weather_advisory(self, *, month: str, detailed: bool = False, **request_options: Any) -> Any | APIResponse:
        """Download weather advisory"""
        return await self._call_operation('downloadWeatherAdvisory', {'month': month}, body=MISSING, detailed=detailed, **request_options)

    async def download_index_weather_obs(self, *, detailed: bool = False, **request_options: Any) -> models.DownloadIndex | APIResponse:
        """Download index weather obs"""
        return await self._call_operation('downloadIndexWeatherObs', {}, body=MISSING, detailed=detailed, **request_options)

    async def download_weather_obs(self, *, month: str, detailed: bool = False, **request_options: Any) -> Any | APIResponse:
        """Download weather obs"""
        return await self._call_operation('downloadWeatherObs', {'month': month}, body=MISSING, detailed=detailed, **request_options)

    async def download_index_weather_warning(self, *, detailed: bool = False, **request_options: Any) -> models.DownloadIndex | APIResponse:
        """Download index weather warning"""
        return await self._call_operation('downloadIndexWeatherWarning', {}, body=MISSING, detailed=detailed, **request_options)

    async def download_weather_warning(self, *, month: str, detailed: bool = False, **request_options: Any) -> Any | APIResponse:
        """Download weather warning"""
        return await self._call_operation('downloadWeatherWarning', {'month': month}, body=MISSING, detailed=detailed, **request_options)

    async def download_index_work_closure(self, *, detailed: bool = False, **request_options: Any) -> models.DownloadIndex | APIResponse:
        """Download index work closure"""
        return await self._call_operation('downloadIndexWorkClosure', {}, body=MISSING, detailed=detailed, **request_options)

    async def download_work_closure(self, *, month: str, detailed: bool = False, **request_options: Any) -> Any | APIResponse:
        """Download work closure"""
        return await self._call_operation('downloadWorkClosure', {'month': month}, body=MISSING, detailed=detailed, **request_options)
