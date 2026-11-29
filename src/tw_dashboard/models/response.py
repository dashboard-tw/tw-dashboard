"""Response models"""

from __future__ import annotations

from dataclasses import dataclass

from ..model import DataObject
from ..utils import MISSING, _Missing
from .metadata import DatasetSummary, Field


@dataclass(kw_only=True)
class DescribeAedData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeAqiForecastData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeAqiObsData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeBikeAvailabilityData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeBuildingPermitData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeBusStopData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeCancerIncidenceData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeCarParkData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeChildcareCenterData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeClimateData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeCloudLayerData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeCountyForecastData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeCrimeMonthData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeCropOutputData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeDeathCauseData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeDebrisAlertData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeDengueDailyData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeDisasterAlertData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeDrugClaimData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeEarthquakeLocalData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeEarthquakeData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeEconIndicatorData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeElectionLiveData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeElectionData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeErCrowdingData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeEvLiveData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeFarmPriceData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeFireIncidentData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeFisheryData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeFlightData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeFloodSensorData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeFoodRejectionData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeForeignResidentData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeFreewayTrafficData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeFuelPriceData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeFuelStationData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeHealthWeatherData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeHogTradeData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeHomeCareData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeImagingDeviceData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeIncomeTownData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeIndustryStatData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeLibraryData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeLowIncomeData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeLtcFacilityData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeMarineObsData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeMarketDailyData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeMedicalFacilityData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeNhiIndicatorData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeNhiVisitData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeOccInjuryData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeParentalLeaveData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribePopulationYearData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribePoultryPriceData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribePowerGenData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribePowerLoadData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribePowerOutageData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribePowerPeakDailyData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribePowerRegionData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribePowerSalesData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribePowerSupplyDailyData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribePowerSupplyForecastData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeProtectionCaseData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribePublicToiletData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeRadarImageData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeRadarLayerData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeRailAlertData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeRainObsData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeRealEstateData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeReferendumData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeRenewableMonthData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeReservoirObsData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeRiverLevelData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeRiverQualityData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeSatelliteImageData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeSchoolData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeSchoolStudentsData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeSelfPayItemData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeShelterAnimalData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeShelterReportData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeShelterData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeShelterStatsData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeSportsVenueData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeSunMoonData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeTaxRevenueData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeTideForecastData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeTourismAttractionData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeTourismHotelData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeTownForecastData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeTownForecastWeekData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeTraLiveData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeTradeData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeTrafficAccidentData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeTsunamiData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeTyphoonTrackData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeTyphoonWarningData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeUnempCountyData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeUvObsData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeVisitorArrivalData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeVitalMonthData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeWageMonthData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeWasteData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeWaterOutageData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeWaterOutageTaipeiData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeWeatherAdvisoryData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeWeatherObsData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeWeatherWarningData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeWelfareFacilityData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeWindLayerData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING




@dataclass(kw_only=True)
class DescribeWorkClosureData(DataObject):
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
    max_range_days: int | _Missing = MISSING
    page_size: int | _Missing = MISSING










































































































































































































































































































































































































__all__ = ['DescribeAedData', 'DescribeAedDataHistory', 'DescribeAqiForecastData', 'DescribeAqiForecastDataHistory', 'DescribeAqiObsData', 'DescribeAqiObsDataHistory', 'DescribeBikeAvailabilityData', 'DescribeBikeAvailabilityDataHistory', 'DescribeBuildingPermitData', 'DescribeBuildingPermitDataHistory', 'DescribeBusStopData', 'DescribeBusStopDataHistory', 'DescribeCancerIncidenceData', 'DescribeCancerIncidenceDataHistory', 'DescribeCarParkData', 'DescribeCarParkDataHistory', 'DescribeChildcareCenterData', 'DescribeChildcareCenterDataHistory', 'DescribeClimateData', 'DescribeClimateDataHistory', 'DescribeCloudLayerData', 'DescribeCloudLayerDataHistory', 'DescribeCountyForecastData', 'DescribeCountyForecastDataHistory', 'DescribeCrimeMonthData', 'DescribeCrimeMonthDataHistory', 'DescribeCropOutputData', 'DescribeCropOutputDataHistory', 'DescribeDeathCauseData', 'DescribeDeathCauseDataHistory', 'DescribeDebrisAlertData', 'DescribeDebrisAlertDataHistory', 'DescribeDengueDailyData', 'DescribeDengueDailyDataHistory', 'DescribeDisasterAlertData', 'DescribeDisasterAlertDataHistory', 'DescribeDrugClaimData', 'DescribeDrugClaimDataHistory', 'DescribeEarthquakeLocalData', 'DescribeEarthquakeLocalDataHistory', 'DescribeEarthquakeData', 'DescribeEarthquakeDataHistory', 'DescribeEconIndicatorData', 'DescribeEconIndicatorDataHistory', 'DescribeElectionLiveData', 'DescribeElectionLiveDataHistory', 'DescribeElectionData', 'DescribeElectionDataHistory', 'DescribeErCrowdingData', 'DescribeErCrowdingDataHistory', 'DescribeEvLiveData', 'DescribeEvLiveDataHistory', 'DescribeFarmPriceData', 'DescribeFarmPriceDataHistory', 'DescribeFireIncidentData', 'DescribeFireIncidentDataHistory', 'DescribeFisheryData', 'DescribeFisheryDataHistory', 'DescribeFlightData', 'DescribeFlightDataHistory', 'DescribeFloodSensorData', 'DescribeFloodSensorDataHistory', 'DescribeFoodRejectionData', 'DescribeFoodRejectionDataHistory', 'DescribeForeignResidentData', 'DescribeForeignResidentDataHistory', 'DescribeFreewayTrafficData', 'DescribeFreewayTrafficDataHistory', 'DescribeFuelPriceData', 'DescribeFuelPriceDataHistory', 'DescribeFuelStationData', 'DescribeFuelStationDataHistory', 'DescribeHealthWeatherData', 'DescribeHealthWeatherDataHistory', 'DescribeHogTradeData', 'DescribeHogTradeDataHistory', 'DescribeHomeCareData', 'DescribeHomeCareDataHistory', 'DescribeImagingDeviceData', 'DescribeImagingDeviceDataHistory', 'DescribeIncomeTownData', 'DescribeIncomeTownDataHistory', 'DescribeIndustryStatData', 'DescribeIndustryStatDataHistory', 'DescribeLibraryData', 'DescribeLibraryDataHistory', 'DescribeLowIncomeData', 'DescribeLowIncomeDataHistory', 'DescribeLtcFacilityData', 'DescribeLtcFacilityDataHistory', 'DescribeMarineObsData', 'DescribeMarineObsDataHistory', 'DescribeMarketDailyData', 'DescribeMarketDailyDataHistory', 'DescribeMedicalFacilityData', 'DescribeMedicalFacilityDataHistory', 'DescribeNhiIndicatorData', 'DescribeNhiIndicatorDataHistory', 'DescribeNhiVisitData', 'DescribeNhiVisitDataHistory', 'DescribeOccInjuryData', 'DescribeOccInjuryDataHistory', 'DescribeParentalLeaveData', 'DescribeParentalLeaveDataHistory', 'DescribePopulationYearData', 'DescribePopulationYearDataHistory', 'DescribePoultryPriceData', 'DescribePoultryPriceDataHistory', 'DescribePowerGenData', 'DescribePowerGenDataHistory', 'DescribePowerLoadData', 'DescribePowerLoadDataHistory', 'DescribePowerOutageData', 'DescribePowerOutageDataHistory', 'DescribePowerPeakDailyData', 'DescribePowerPeakDailyDataHistory', 'DescribePowerRegionData', 'DescribePowerRegionDataHistory', 'DescribePowerSalesData', 'DescribePowerSalesDataHistory', 'DescribePowerSupplyDailyData', 'DescribePowerSupplyDailyDataHistory', 'DescribePowerSupplyForecastData', 'DescribePowerSupplyForecastDataHistory', 'DescribeProtectionCaseData', 'DescribeProtectionCaseDataHistory', 'DescribePublicToiletData', 'DescribePublicToiletDataHistory', 'DescribeRadarImageData', 'DescribeRadarImageDataHistory', 'DescribeRadarLayerData', 'DescribeRadarLayerDataHistory', 'DescribeRailAlertData', 'DescribeRailAlertDataHistory', 'DescribeRainObsData', 'DescribeRainObsDataHistory', 'DescribeRealEstateData', 'DescribeRealEstateDataHistory', 'DescribeReferendumData', 'DescribeReferendumDataHistory', 'DescribeRenewableMonthData', 'DescribeRenewableMonthDataHistory', 'DescribeReservoirObsData', 'DescribeReservoirObsDataHistory', 'DescribeRiverLevelData', 'DescribeRiverLevelDataHistory', 'DescribeRiverQualityData', 'DescribeRiverQualityDataHistory', 'DescribeSatelliteImageData', 'DescribeSatelliteImageDataHistory', 'DescribeSchoolData', 'DescribeSchoolDataHistory', 'DescribeSchoolStudentsData', 'DescribeSchoolStudentsDataHistory', 'DescribeSelfPayItemData', 'DescribeSelfPayItemDataHistory', 'DescribeShelterAnimalData', 'DescribeShelterAnimalDataHistory', 'DescribeShelterReportData', 'DescribeShelterReportDataHistory', 'DescribeShelterData', 'DescribeShelterDataHistory', 'DescribeShelterStatsData', 'DescribeShelterStatsDataHistory', 'DescribeSportsVenueData', 'DescribeSportsVenueDataHistory', 'DescribeSunMoonData', 'DescribeSunMoonDataHistory', 'DescribeTaxRevenueData', 'DescribeTaxRevenueDataHistory', 'DescribeTideForecastData', 'DescribeTideForecastDataHistory', 'DescribeTourismAttractionData', 'DescribeTourismAttractionDataHistory', 'DescribeTourismHotelData', 'DescribeTourismHotelDataHistory', 'DescribeTownForecastData', 'DescribeTownForecastDataHistory', 'DescribeTownForecastWeekData', 'DescribeTownForecastWeekDataHistory', 'DescribeTraLiveData', 'DescribeTraLiveDataHistory', 'DescribeTradeData', 'DescribeTradeDataHistory', 'DescribeTrafficAccidentData', 'DescribeTrafficAccidentDataHistory', 'DescribeTsunamiData', 'DescribeTsunamiDataHistory', 'DescribeTyphoonTrackData', 'DescribeTyphoonTrackDataHistory', 'DescribeTyphoonWarningData', 'DescribeTyphoonWarningDataHistory', 'DescribeUnempCountyData', 'DescribeUnempCountyDataHistory', 'DescribeUvObsData', 'DescribeUvObsDataHistory', 'DescribeVisitorArrivalData', 'DescribeVisitorArrivalDataHistory', 'DescribeVitalMonthData', 'DescribeVitalMonthDataHistory', 'DescribeWageMonthData', 'DescribeWageMonthDataHistory', 'DescribeWasteData', 'DescribeWasteDataHistory', 'DescribeWaterOutageData', 'DescribeWaterOutageDataHistory', 'DescribeWaterOutageTaipeiData', 'DescribeWaterOutageTaipeiDataHistory', 'DescribeWeatherAdvisoryData', 'DescribeWeatherAdvisoryDataHistory', 'DescribeWeatherObsData', 'DescribeWeatherObsDataHistory', 'DescribeWeatherWarningData', 'DescribeWeatherWarningDataHistory', 'DescribeWelfareFacilityData', 'DescribeWelfareFacilityDataHistory', 'DescribeWindLayerData', 'DescribeWindLayerDataHistory', 'DescribeWorkClosureData', 'DescribeWorkClosureDataHistory']
