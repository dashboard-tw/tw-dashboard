"""Response models"""

from __future__ import annotations

from dataclasses import dataclass

from ..model import DataObject
from ..utils import MISSING, _Missing
from .metadata import DatasetSummary, Field


@dataclass(kw_only=True)
class DescribeAedData(DataObject):
    __schema_name__ = 'DescribeAedData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeAedDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeAedDataHistory(DataObject):
    __schema_name__ = 'DescribeAedDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeAqiForecastData(DataObject):
    __schema_name__ = 'DescribeAqiForecastData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeAqiForecastDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeAqiForecastDataHistory(DataObject):
    __schema_name__ = 'DescribeAqiForecastDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeAqiObsData(DataObject):
    __schema_name__ = 'DescribeAqiObsData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeAqiObsDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeAqiObsDataHistory(DataObject):
    __schema_name__ = 'DescribeAqiObsDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeBikeAvailabilityData(DataObject):
    __schema_name__ = 'DescribeBikeAvailabilityData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeBikeAvailabilityDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeBikeAvailabilityDataHistory(DataObject):
    __schema_name__ = 'DescribeBikeAvailabilityDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeBuildingPermitData(DataObject):
    __schema_name__ = 'DescribeBuildingPermitData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeBuildingPermitDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeBuildingPermitDataHistory(DataObject):
    __schema_name__ = 'DescribeBuildingPermitDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeBusStopData(DataObject):
    __schema_name__ = 'DescribeBusStopData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeBusStopDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeBusStopDataHistory(DataObject):
    __schema_name__ = 'DescribeBusStopDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeCancerIncidenceData(DataObject):
    __schema_name__ = 'DescribeCancerIncidenceData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeCancerIncidenceDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeCancerIncidenceDataHistory(DataObject):
    __schema_name__ = 'DescribeCancerIncidenceDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeCarParkData(DataObject):
    __schema_name__ = 'DescribeCarParkData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeCarParkDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeCarParkDataHistory(DataObject):
    __schema_name__ = 'DescribeCarParkDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeChildcareCenterData(DataObject):
    __schema_name__ = 'DescribeChildcareCenterData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeChildcareCenterDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeChildcareCenterDataHistory(DataObject):
    __schema_name__ = 'DescribeChildcareCenterDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeClimateData(DataObject):
    __schema_name__ = 'DescribeClimateData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeClimateDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeClimateDataHistory(DataObject):
    __schema_name__ = 'DescribeClimateDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeCloudLayerData(DataObject):
    __schema_name__ = 'DescribeCloudLayerData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeCloudLayerDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeCloudLayerDataHistory(DataObject):
    __schema_name__ = 'DescribeCloudLayerDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeCountyForecastData(DataObject):
    __schema_name__ = 'DescribeCountyForecastData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeCountyForecastDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeCountyForecastDataHistory(DataObject):
    __schema_name__ = 'DescribeCountyForecastDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeCrimeMonthData(DataObject):
    __schema_name__ = 'DescribeCrimeMonthData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeCrimeMonthDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeCrimeMonthDataHistory(DataObject):
    __schema_name__ = 'DescribeCrimeMonthDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeCropOutputData(DataObject):
    __schema_name__ = 'DescribeCropOutputData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeCropOutputDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeCropOutputDataHistory(DataObject):
    __schema_name__ = 'DescribeCropOutputDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeDeathCauseData(DataObject):
    __schema_name__ = 'DescribeDeathCauseData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeDeathCauseDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeDeathCauseDataHistory(DataObject):
    __schema_name__ = 'DescribeDeathCauseDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeDebrisAlertData(DataObject):
    __schema_name__ = 'DescribeDebrisAlertData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeDebrisAlertDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeDebrisAlertDataHistory(DataObject):
    __schema_name__ = 'DescribeDebrisAlertDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeDengueDailyData(DataObject):
    __schema_name__ = 'DescribeDengueDailyData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeDengueDailyDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeDengueDailyDataHistory(DataObject):
    __schema_name__ = 'DescribeDengueDailyDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeDisasterAlertData(DataObject):
    __schema_name__ = 'DescribeDisasterAlertData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeDisasterAlertDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeDisasterAlertDataHistory(DataObject):
    __schema_name__ = 'DescribeDisasterAlertDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeDrugClaimData(DataObject):
    __schema_name__ = 'DescribeDrugClaimData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeDrugClaimDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeDrugClaimDataHistory(DataObject):
    __schema_name__ = 'DescribeDrugClaimDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeEarthquakeLocalData(DataObject):
    __schema_name__ = 'DescribeEarthquakeLocalData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeEarthquakeLocalDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeEarthquakeLocalDataHistory(DataObject):
    __schema_name__ = 'DescribeEarthquakeLocalDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeEarthquakeData(DataObject):
    __schema_name__ = 'DescribeEarthquakeData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeEarthquakeDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeEarthquakeDataHistory(DataObject):
    __schema_name__ = 'DescribeEarthquakeDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeEconIndicatorData(DataObject):
    __schema_name__ = 'DescribeEconIndicatorData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeEconIndicatorDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeEconIndicatorDataHistory(DataObject):
    __schema_name__ = 'DescribeEconIndicatorDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeElectionLiveData(DataObject):
    __schema_name__ = 'DescribeElectionLiveData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeElectionLiveDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeElectionLiveDataHistory(DataObject):
    __schema_name__ = 'DescribeElectionLiveDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeElectionData(DataObject):
    __schema_name__ = 'DescribeElectionData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeElectionDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeElectionDataHistory(DataObject):
    __schema_name__ = 'DescribeElectionDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeErCrowdingData(DataObject):
    __schema_name__ = 'DescribeErCrowdingData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeErCrowdingDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeErCrowdingDataHistory(DataObject):
    __schema_name__ = 'DescribeErCrowdingDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeEvLiveData(DataObject):
    __schema_name__ = 'DescribeEvLiveData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeEvLiveDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeEvLiveDataHistory(DataObject):
    __schema_name__ = 'DescribeEvLiveDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeFarmPriceData(DataObject):
    __schema_name__ = 'DescribeFarmPriceData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeFarmPriceDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeFarmPriceDataHistory(DataObject):
    __schema_name__ = 'DescribeFarmPriceDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeFireIncidentData(DataObject):
    __schema_name__ = 'DescribeFireIncidentData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeFireIncidentDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeFireIncidentDataHistory(DataObject):
    __schema_name__ = 'DescribeFireIncidentDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeFisheryData(DataObject):
    __schema_name__ = 'DescribeFisheryData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeFisheryDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeFisheryDataHistory(DataObject):
    __schema_name__ = 'DescribeFisheryDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeFlightData(DataObject):
    __schema_name__ = 'DescribeFlightData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeFlightDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeFlightDataHistory(DataObject):
    __schema_name__ = 'DescribeFlightDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeFloodSensorData(DataObject):
    __schema_name__ = 'DescribeFloodSensorData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeFloodSensorDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeFloodSensorDataHistory(DataObject):
    __schema_name__ = 'DescribeFloodSensorDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeFoodRejectionData(DataObject):
    __schema_name__ = 'DescribeFoodRejectionData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeFoodRejectionDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeFoodRejectionDataHistory(DataObject):
    __schema_name__ = 'DescribeFoodRejectionDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeForeignResidentData(DataObject):
    __schema_name__ = 'DescribeForeignResidentData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeForeignResidentDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeForeignResidentDataHistory(DataObject):
    __schema_name__ = 'DescribeForeignResidentDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeFreewayTrafficData(DataObject):
    __schema_name__ = 'DescribeFreewayTrafficData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeFreewayTrafficDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeFreewayTrafficDataHistory(DataObject):
    __schema_name__ = 'DescribeFreewayTrafficDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeFuelPriceData(DataObject):
    __schema_name__ = 'DescribeFuelPriceData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeFuelPriceDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeFuelPriceDataHistory(DataObject):
    __schema_name__ = 'DescribeFuelPriceDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeFuelStationData(DataObject):
    __schema_name__ = 'DescribeFuelStationData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeFuelStationDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeFuelStationDataHistory(DataObject):
    __schema_name__ = 'DescribeFuelStationDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeHealthWeatherData(DataObject):
    __schema_name__ = 'DescribeHealthWeatherData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeHealthWeatherDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeHealthWeatherDataHistory(DataObject):
    __schema_name__ = 'DescribeHealthWeatherDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeHogTradeData(DataObject):
    __schema_name__ = 'DescribeHogTradeData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeHogTradeDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeHogTradeDataHistory(DataObject):
    __schema_name__ = 'DescribeHogTradeDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeHomeCareData(DataObject):
    __schema_name__ = 'DescribeHomeCareData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeHomeCareDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeHomeCareDataHistory(DataObject):
    __schema_name__ = 'DescribeHomeCareDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeImagingDeviceData(DataObject):
    __schema_name__ = 'DescribeImagingDeviceData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeImagingDeviceDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeImagingDeviceDataHistory(DataObject):
    __schema_name__ = 'DescribeImagingDeviceDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeIncomeTownData(DataObject):
    __schema_name__ = 'DescribeIncomeTownData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeIncomeTownDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeIncomeTownDataHistory(DataObject):
    __schema_name__ = 'DescribeIncomeTownDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeIndustryStatData(DataObject):
    __schema_name__ = 'DescribeIndustryStatData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeIndustryStatDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeIndustryStatDataHistory(DataObject):
    __schema_name__ = 'DescribeIndustryStatDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeLibraryData(DataObject):
    __schema_name__ = 'DescribeLibraryData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeLibraryDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeLibraryDataHistory(DataObject):
    __schema_name__ = 'DescribeLibraryDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeLowIncomeData(DataObject):
    __schema_name__ = 'DescribeLowIncomeData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeLowIncomeDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeLowIncomeDataHistory(DataObject):
    __schema_name__ = 'DescribeLowIncomeDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeLtcFacilityData(DataObject):
    __schema_name__ = 'DescribeLtcFacilityData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeLtcFacilityDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeLtcFacilityDataHistory(DataObject):
    __schema_name__ = 'DescribeLtcFacilityDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeMarineObsData(DataObject):
    __schema_name__ = 'DescribeMarineObsData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeMarineObsDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeMarineObsDataHistory(DataObject):
    __schema_name__ = 'DescribeMarineObsDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeMarketDailyData(DataObject):
    __schema_name__ = 'DescribeMarketDailyData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeMarketDailyDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeMarketDailyDataHistory(DataObject):
    __schema_name__ = 'DescribeMarketDailyDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeMedicalFacilityData(DataObject):
    __schema_name__ = 'DescribeMedicalFacilityData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeMedicalFacilityDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeMedicalFacilityDataHistory(DataObject):
    __schema_name__ = 'DescribeMedicalFacilityDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeNhiIndicatorData(DataObject):
    __schema_name__ = 'DescribeNhiIndicatorData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeNhiIndicatorDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeNhiIndicatorDataHistory(DataObject):
    __schema_name__ = 'DescribeNhiIndicatorDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeNhiVisitData(DataObject):
    __schema_name__ = 'DescribeNhiVisitData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeNhiVisitDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeNhiVisitDataHistory(DataObject):
    __schema_name__ = 'DescribeNhiVisitDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeOccInjuryData(DataObject):
    __schema_name__ = 'DescribeOccInjuryData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeOccInjuryDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeOccInjuryDataHistory(DataObject):
    __schema_name__ = 'DescribeOccInjuryDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeParentalLeaveData(DataObject):
    __schema_name__ = 'DescribeParentalLeaveData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeParentalLeaveDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeParentalLeaveDataHistory(DataObject):
    __schema_name__ = 'DescribeParentalLeaveDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribePopulationYearData(DataObject):
    __schema_name__ = 'DescribePopulationYearData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribePopulationYearDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribePopulationYearDataHistory(DataObject):
    __schema_name__ = 'DescribePopulationYearDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribePoultryPriceData(DataObject):
    __schema_name__ = 'DescribePoultryPriceData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribePoultryPriceDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribePoultryPriceDataHistory(DataObject):
    __schema_name__ = 'DescribePoultryPriceDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribePowerGenData(DataObject):
    __schema_name__ = 'DescribePowerGenData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribePowerGenDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribePowerGenDataHistory(DataObject):
    __schema_name__ = 'DescribePowerGenDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribePowerLoadData(DataObject):
    __schema_name__ = 'DescribePowerLoadData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribePowerLoadDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribePowerLoadDataHistory(DataObject):
    __schema_name__ = 'DescribePowerLoadDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribePowerOutageData(DataObject):
    __schema_name__ = 'DescribePowerOutageData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribePowerOutageDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribePowerOutageDataHistory(DataObject):
    __schema_name__ = 'DescribePowerOutageDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribePowerPeakDailyData(DataObject):
    __schema_name__ = 'DescribePowerPeakDailyData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribePowerPeakDailyDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribePowerPeakDailyDataHistory(DataObject):
    __schema_name__ = 'DescribePowerPeakDailyDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribePowerRegionData(DataObject):
    __schema_name__ = 'DescribePowerRegionData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribePowerRegionDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribePowerRegionDataHistory(DataObject):
    __schema_name__ = 'DescribePowerRegionDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribePowerSalesData(DataObject):
    __schema_name__ = 'DescribePowerSalesData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribePowerSalesDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribePowerSalesDataHistory(DataObject):
    __schema_name__ = 'DescribePowerSalesDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribePowerSupplyDailyData(DataObject):
    __schema_name__ = 'DescribePowerSupplyDailyData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribePowerSupplyDailyDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribePowerSupplyDailyDataHistory(DataObject):
    __schema_name__ = 'DescribePowerSupplyDailyDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribePowerSupplyForecastData(DataObject):
    __schema_name__ = 'DescribePowerSupplyForecastData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribePowerSupplyForecastDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribePowerSupplyForecastDataHistory(DataObject):
    __schema_name__ = 'DescribePowerSupplyForecastDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeProtectionCaseData(DataObject):
    __schema_name__ = 'DescribeProtectionCaseData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeProtectionCaseDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeProtectionCaseDataHistory(DataObject):
    __schema_name__ = 'DescribeProtectionCaseDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribePublicToiletData(DataObject):
    __schema_name__ = 'DescribePublicToiletData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribePublicToiletDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribePublicToiletDataHistory(DataObject):
    __schema_name__ = 'DescribePublicToiletDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeRadarImageData(DataObject):
    __schema_name__ = 'DescribeRadarImageData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeRadarImageDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeRadarImageDataHistory(DataObject):
    __schema_name__ = 'DescribeRadarImageDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeRadarLayerData(DataObject):
    __schema_name__ = 'DescribeRadarLayerData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeRadarLayerDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeRadarLayerDataHistory(DataObject):
    __schema_name__ = 'DescribeRadarLayerDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeRailAlertData(DataObject):
    __schema_name__ = 'DescribeRailAlertData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeRailAlertDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeRailAlertDataHistory(DataObject):
    __schema_name__ = 'DescribeRailAlertDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeRainObsData(DataObject):
    __schema_name__ = 'DescribeRainObsData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeRainObsDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeRainObsDataHistory(DataObject):
    __schema_name__ = 'DescribeRainObsDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeRealEstateData(DataObject):
    __schema_name__ = 'DescribeRealEstateData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeRealEstateDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeRealEstateDataHistory(DataObject):
    __schema_name__ = 'DescribeRealEstateDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeReferendumData(DataObject):
    __schema_name__ = 'DescribeReferendumData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeReferendumDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeReferendumDataHistory(DataObject):
    __schema_name__ = 'DescribeReferendumDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeRenewableMonthData(DataObject):
    __schema_name__ = 'DescribeRenewableMonthData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeRenewableMonthDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeRenewableMonthDataHistory(DataObject):
    __schema_name__ = 'DescribeRenewableMonthDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeReservoirObsData(DataObject):
    __schema_name__ = 'DescribeReservoirObsData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeReservoirObsDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeReservoirObsDataHistory(DataObject):
    __schema_name__ = 'DescribeReservoirObsDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeRiverLevelData(DataObject):
    __schema_name__ = 'DescribeRiverLevelData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeRiverLevelDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeRiverLevelDataHistory(DataObject):
    __schema_name__ = 'DescribeRiverLevelDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeRiverQualityData(DataObject):
    __schema_name__ = 'DescribeRiverQualityData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeRiverQualityDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeRiverQualityDataHistory(DataObject):
    __schema_name__ = 'DescribeRiverQualityDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeSatelliteImageData(DataObject):
    __schema_name__ = 'DescribeSatelliteImageData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeSatelliteImageDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeSatelliteImageDataHistory(DataObject):
    __schema_name__ = 'DescribeSatelliteImageDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeSchoolData(DataObject):
    __schema_name__ = 'DescribeSchoolData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeSchoolDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeSchoolDataHistory(DataObject):
    __schema_name__ = 'DescribeSchoolDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeSchoolStudentsData(DataObject):
    __schema_name__ = 'DescribeSchoolStudentsData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeSchoolStudentsDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeSchoolStudentsDataHistory(DataObject):
    __schema_name__ = 'DescribeSchoolStudentsDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeSelfPayItemData(DataObject):
    __schema_name__ = 'DescribeSelfPayItemData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeSelfPayItemDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeSelfPayItemDataHistory(DataObject):
    __schema_name__ = 'DescribeSelfPayItemDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeShelterAnimalData(DataObject):
    __schema_name__ = 'DescribeShelterAnimalData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeShelterAnimalDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeShelterAnimalDataHistory(DataObject):
    __schema_name__ = 'DescribeShelterAnimalDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeShelterReportData(DataObject):
    __schema_name__ = 'DescribeShelterReportData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeShelterReportDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeShelterReportDataHistory(DataObject):
    __schema_name__ = 'DescribeShelterReportDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeShelterData(DataObject):
    __schema_name__ = 'DescribeShelterData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeShelterDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeShelterDataHistory(DataObject):
    __schema_name__ = 'DescribeShelterDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeShelterStatsData(DataObject):
    __schema_name__ = 'DescribeShelterStatsData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeShelterStatsDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeShelterStatsDataHistory(DataObject):
    __schema_name__ = 'DescribeShelterStatsDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeSportsVenueData(DataObject):
    __schema_name__ = 'DescribeSportsVenueData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeSportsVenueDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeSportsVenueDataHistory(DataObject):
    __schema_name__ = 'DescribeSportsVenueDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeSunMoonData(DataObject):
    __schema_name__ = 'DescribeSunMoonData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeSunMoonDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeSunMoonDataHistory(DataObject):
    __schema_name__ = 'DescribeSunMoonDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeTaxRevenueData(DataObject):
    __schema_name__ = 'DescribeTaxRevenueData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeTaxRevenueDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeTaxRevenueDataHistory(DataObject):
    __schema_name__ = 'DescribeTaxRevenueDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeTideForecastData(DataObject):
    __schema_name__ = 'DescribeTideForecastData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeTideForecastDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeTideForecastDataHistory(DataObject):
    __schema_name__ = 'DescribeTideForecastDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeTourismAttractionData(DataObject):
    __schema_name__ = 'DescribeTourismAttractionData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeTourismAttractionDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeTourismAttractionDataHistory(DataObject):
    __schema_name__ = 'DescribeTourismAttractionDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeTourismHotelData(DataObject):
    __schema_name__ = 'DescribeTourismHotelData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeTourismHotelDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeTourismHotelDataHistory(DataObject):
    __schema_name__ = 'DescribeTourismHotelDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeTownForecastData(DataObject):
    __schema_name__ = 'DescribeTownForecastData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeTownForecastDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeTownForecastDataHistory(DataObject):
    __schema_name__ = 'DescribeTownForecastDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeTownForecastWeekData(DataObject):
    __schema_name__ = 'DescribeTownForecastWeekData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeTownForecastWeekDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeTownForecastWeekDataHistory(DataObject):
    __schema_name__ = 'DescribeTownForecastWeekDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeTraLiveData(DataObject):
    __schema_name__ = 'DescribeTraLiveData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeTraLiveDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeTraLiveDataHistory(DataObject):
    __schema_name__ = 'DescribeTraLiveDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeTradeData(DataObject):
    __schema_name__ = 'DescribeTradeData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeTradeDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeTradeDataHistory(DataObject):
    __schema_name__ = 'DescribeTradeDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeTrafficAccidentData(DataObject):
    __schema_name__ = 'DescribeTrafficAccidentData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeTrafficAccidentDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeTrafficAccidentDataHistory(DataObject):
    __schema_name__ = 'DescribeTrafficAccidentDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeTsunamiData(DataObject):
    __schema_name__ = 'DescribeTsunamiData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeTsunamiDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeTsunamiDataHistory(DataObject):
    __schema_name__ = 'DescribeTsunamiDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeTyphoonTrackData(DataObject):
    __schema_name__ = 'DescribeTyphoonTrackData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeTyphoonTrackDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeTyphoonTrackDataHistory(DataObject):
    __schema_name__ = 'DescribeTyphoonTrackDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeTyphoonWarningData(DataObject):
    __schema_name__ = 'DescribeTyphoonWarningData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeTyphoonWarningDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeTyphoonWarningDataHistory(DataObject):
    __schema_name__ = 'DescribeTyphoonWarningDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeUnempCountyData(DataObject):
    __schema_name__ = 'DescribeUnempCountyData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeUnempCountyDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeUnempCountyDataHistory(DataObject):
    __schema_name__ = 'DescribeUnempCountyDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeUvObsData(DataObject):
    __schema_name__ = 'DescribeUvObsData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeUvObsDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeUvObsDataHistory(DataObject):
    __schema_name__ = 'DescribeUvObsDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeVisitorArrivalData(DataObject):
    __schema_name__ = 'DescribeVisitorArrivalData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeVisitorArrivalDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeVisitorArrivalDataHistory(DataObject):
    __schema_name__ = 'DescribeVisitorArrivalDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeVitalMonthData(DataObject):
    __schema_name__ = 'DescribeVitalMonthData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeVitalMonthDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeVitalMonthDataHistory(DataObject):
    __schema_name__ = 'DescribeVitalMonthDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeWageMonthData(DataObject):
    __schema_name__ = 'DescribeWageMonthData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeWageMonthDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeWageMonthDataHistory(DataObject):
    __schema_name__ = 'DescribeWageMonthDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeWasteData(DataObject):
    __schema_name__ = 'DescribeWasteData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeWasteDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeWasteDataHistory(DataObject):
    __schema_name__ = 'DescribeWasteDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeWaterOutageData(DataObject):
    __schema_name__ = 'DescribeWaterOutageData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeWaterOutageDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeWaterOutageDataHistory(DataObject):
    __schema_name__ = 'DescribeWaterOutageDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeWaterOutageTaipeiData(DataObject):
    __schema_name__ = 'DescribeWaterOutageTaipeiData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeWaterOutageTaipeiDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeWaterOutageTaipeiDataHistory(DataObject):
    __schema_name__ = 'DescribeWaterOutageTaipeiDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeWeatherAdvisoryData(DataObject):
    __schema_name__ = 'DescribeWeatherAdvisoryData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeWeatherAdvisoryDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeWeatherAdvisoryDataHistory(DataObject):
    __schema_name__ = 'DescribeWeatherAdvisoryDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeWeatherObsData(DataObject):
    __schema_name__ = 'DescribeWeatherObsData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeWeatherObsDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeWeatherObsDataHistory(DataObject):
    __schema_name__ = 'DescribeWeatherObsDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeWeatherWarningData(DataObject):
    __schema_name__ = 'DescribeWeatherWarningData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeWeatherWarningDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeWeatherWarningDataHistory(DataObject):
    __schema_name__ = 'DescribeWeatherWarningDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeWelfareFacilityData(DataObject):
    __schema_name__ = 'DescribeWelfareFacilityData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeWelfareFacilityDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeWelfareFacilityDataHistory(DataObject):
    __schema_name__ = 'DescribeWelfareFacilityDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeWindLayerData(DataObject):
    __schema_name__ = 'DescribeWindLayerData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeWindLayerDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeWindLayerDataHistory(DataObject):
    __schema_name__ = 'DescribeWindLayerDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeWorkClosureData(DataObject):
    __schema_name__ = 'DescribeWorkClosureData'
    dataset: DatasetSummary | _Missing = MISSING
    downloads: str | _Missing = MISSING
    fields: list[Field] | _Missing = MISSING
    has_history: bool | _Missing = MISSING
    history: DescribeWorkClosureDataHistory | _Missing = MISSING
    latest_fields: list[Field] | _Missing = MISSING
    latest_paged: bool | _Missing = MISSING
    site_fields: list[Field] | _Missing = MISSING


@dataclass(kw_only=True)
class DescribeWorkClosureDataHistory(DataObject):
    __schema_name__ = 'DescribeWorkClosureDataHistory'
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING










































































































































































































































































































































































































__all__ = ['DescribeAedData', 'DescribeAedDataHistory', 'DescribeAqiForecastData', 'DescribeAqiForecastDataHistory', 'DescribeAqiObsData', 'DescribeAqiObsDataHistory', 'DescribeBikeAvailabilityData', 'DescribeBikeAvailabilityDataHistory', 'DescribeBuildingPermitData', 'DescribeBuildingPermitDataHistory', 'DescribeBusStopData', 'DescribeBusStopDataHistory', 'DescribeCancerIncidenceData', 'DescribeCancerIncidenceDataHistory', 'DescribeCarParkData', 'DescribeCarParkDataHistory', 'DescribeChildcareCenterData', 'DescribeChildcareCenterDataHistory', 'DescribeClimateData', 'DescribeClimateDataHistory', 'DescribeCloudLayerData', 'DescribeCloudLayerDataHistory', 'DescribeCountyForecastData', 'DescribeCountyForecastDataHistory', 'DescribeCrimeMonthData', 'DescribeCrimeMonthDataHistory', 'DescribeCropOutputData', 'DescribeCropOutputDataHistory', 'DescribeDeathCauseData', 'DescribeDeathCauseDataHistory', 'DescribeDebrisAlertData', 'DescribeDebrisAlertDataHistory', 'DescribeDengueDailyData', 'DescribeDengueDailyDataHistory', 'DescribeDisasterAlertData', 'DescribeDisasterAlertDataHistory', 'DescribeDrugClaimData', 'DescribeDrugClaimDataHistory', 'DescribeEarthquakeLocalData', 'DescribeEarthquakeLocalDataHistory', 'DescribeEarthquakeData', 'DescribeEarthquakeDataHistory', 'DescribeEconIndicatorData', 'DescribeEconIndicatorDataHistory', 'DescribeElectionLiveData', 'DescribeElectionLiveDataHistory', 'DescribeElectionData', 'DescribeElectionDataHistory', 'DescribeErCrowdingData', 'DescribeErCrowdingDataHistory', 'DescribeEvLiveData', 'DescribeEvLiveDataHistory', 'DescribeFarmPriceData', 'DescribeFarmPriceDataHistory', 'DescribeFireIncidentData', 'DescribeFireIncidentDataHistory', 'DescribeFisheryData', 'DescribeFisheryDataHistory', 'DescribeFlightData', 'DescribeFlightDataHistory', 'DescribeFloodSensorData', 'DescribeFloodSensorDataHistory', 'DescribeFoodRejectionData', 'DescribeFoodRejectionDataHistory', 'DescribeForeignResidentData', 'DescribeForeignResidentDataHistory', 'DescribeFreewayTrafficData', 'DescribeFreewayTrafficDataHistory', 'DescribeFuelPriceData', 'DescribeFuelPriceDataHistory', 'DescribeFuelStationData', 'DescribeFuelStationDataHistory', 'DescribeHealthWeatherData', 'DescribeHealthWeatherDataHistory', 'DescribeHogTradeData', 'DescribeHogTradeDataHistory', 'DescribeHomeCareData', 'DescribeHomeCareDataHistory', 'DescribeImagingDeviceData', 'DescribeImagingDeviceDataHistory', 'DescribeIncomeTownData', 'DescribeIncomeTownDataHistory', 'DescribeIndustryStatData', 'DescribeIndustryStatDataHistory', 'DescribeLibraryData', 'DescribeLibraryDataHistory', 'DescribeLowIncomeData', 'DescribeLowIncomeDataHistory', 'DescribeLtcFacilityData', 'DescribeLtcFacilityDataHistory', 'DescribeMarineObsData', 'DescribeMarineObsDataHistory', 'DescribeMarketDailyData', 'DescribeMarketDailyDataHistory', 'DescribeMedicalFacilityData', 'DescribeMedicalFacilityDataHistory', 'DescribeNhiIndicatorData', 'DescribeNhiIndicatorDataHistory', 'DescribeNhiVisitData', 'DescribeNhiVisitDataHistory', 'DescribeOccInjuryData', 'DescribeOccInjuryDataHistory', 'DescribeParentalLeaveData', 'DescribeParentalLeaveDataHistory', 'DescribePopulationYearData', 'DescribePopulationYearDataHistory', 'DescribePoultryPriceData', 'DescribePoultryPriceDataHistory', 'DescribePowerGenData', 'DescribePowerGenDataHistory', 'DescribePowerLoadData', 'DescribePowerLoadDataHistory', 'DescribePowerOutageData', 'DescribePowerOutageDataHistory', 'DescribePowerPeakDailyData', 'DescribePowerPeakDailyDataHistory', 'DescribePowerRegionData', 'DescribePowerRegionDataHistory', 'DescribePowerSalesData', 'DescribePowerSalesDataHistory', 'DescribePowerSupplyDailyData', 'DescribePowerSupplyDailyDataHistory', 'DescribePowerSupplyForecastData', 'DescribePowerSupplyForecastDataHistory', 'DescribeProtectionCaseData', 'DescribeProtectionCaseDataHistory', 'DescribePublicToiletData', 'DescribePublicToiletDataHistory', 'DescribeRadarImageData', 'DescribeRadarImageDataHistory', 'DescribeRadarLayerData', 'DescribeRadarLayerDataHistory', 'DescribeRailAlertData', 'DescribeRailAlertDataHistory', 'DescribeRainObsData', 'DescribeRainObsDataHistory', 'DescribeRealEstateData', 'DescribeRealEstateDataHistory', 'DescribeReferendumData', 'DescribeReferendumDataHistory', 'DescribeRenewableMonthData', 'DescribeRenewableMonthDataHistory', 'DescribeReservoirObsData', 'DescribeReservoirObsDataHistory', 'DescribeRiverLevelData', 'DescribeRiverLevelDataHistory', 'DescribeRiverQualityData', 'DescribeRiverQualityDataHistory', 'DescribeSatelliteImageData', 'DescribeSatelliteImageDataHistory', 'DescribeSchoolData', 'DescribeSchoolDataHistory', 'DescribeSchoolStudentsData', 'DescribeSchoolStudentsDataHistory', 'DescribeSelfPayItemData', 'DescribeSelfPayItemDataHistory', 'DescribeShelterAnimalData', 'DescribeShelterAnimalDataHistory', 'DescribeShelterReportData', 'DescribeShelterReportDataHistory', 'DescribeShelterData', 'DescribeShelterDataHistory', 'DescribeShelterStatsData', 'DescribeShelterStatsDataHistory', 'DescribeSportsVenueData', 'DescribeSportsVenueDataHistory', 'DescribeSunMoonData', 'DescribeSunMoonDataHistory', 'DescribeTaxRevenueData', 'DescribeTaxRevenueDataHistory', 'DescribeTideForecastData', 'DescribeTideForecastDataHistory', 'DescribeTourismAttractionData', 'DescribeTourismAttractionDataHistory', 'DescribeTourismHotelData', 'DescribeTourismHotelDataHistory', 'DescribeTownForecastData', 'DescribeTownForecastDataHistory', 'DescribeTownForecastWeekData', 'DescribeTownForecastWeekDataHistory', 'DescribeTraLiveData', 'DescribeTraLiveDataHistory', 'DescribeTradeData', 'DescribeTradeDataHistory', 'DescribeTrafficAccidentData', 'DescribeTrafficAccidentDataHistory', 'DescribeTsunamiData', 'DescribeTsunamiDataHistory', 'DescribeTyphoonTrackData', 'DescribeTyphoonTrackDataHistory', 'DescribeTyphoonWarningData', 'DescribeTyphoonWarningDataHistory', 'DescribeUnempCountyData', 'DescribeUnempCountyDataHistory', 'DescribeUvObsData', 'DescribeUvObsDataHistory', 'DescribeVisitorArrivalData', 'DescribeVisitorArrivalDataHistory', 'DescribeVitalMonthData', 'DescribeVitalMonthDataHistory', 'DescribeWageMonthData', 'DescribeWageMonthDataHistory', 'DescribeWasteData', 'DescribeWasteDataHistory', 'DescribeWaterOutageData', 'DescribeWaterOutageDataHistory', 'DescribeWaterOutageTaipeiData', 'DescribeWaterOutageTaipeiDataHistory', 'DescribeWeatherAdvisoryData', 'DescribeWeatherAdvisoryDataHistory', 'DescribeWeatherObsData', 'DescribeWeatherObsDataHistory', 'DescribeWeatherWarningData', 'DescribeWeatherWarningDataHistory', 'DescribeWelfareFacilityData', 'DescribeWelfareFacilityDataHistory', 'DescribeWindLayerData', 'DescribeWindLayerDataHistory', 'DescribeWorkClosureData', 'DescribeWorkClosureDataHistory']
