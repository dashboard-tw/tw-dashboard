# API 方法參考

> 此檔由 `python scripts/gen_api_docs.py` 從 `src/tw_dashboard/api.py` 自動產生，請勿手動修改。

`Client` 共提供 **428** 個 API 方法，涵蓋 **110** 個資料集。
所有方法都是 `async`，參數一律以關鍵字傳入（例如 `await client.latest_aqi_obs(county="臺北市")`）。

## 每個方法都有的參數

| 參數 | 說明 |
|---|---|
| `detailed: bool = False` | 設為 `True` 時回傳 `APIResponse`（含 `status`、`headers`、`raw`、`data`、`meta`），否則只回傳 `data`。 |
| `force: bool = False` | GET 回應預設快取 10 分鐘（`Client(cache_ttl=...)` 可調整）。 |
| `if_none_match: str` | 送出 `If-None-Match` 標頭，搭配 ETag 做快取（大部分資料集方法都有）。 |
| `**request_options` | 直接傳給 `aiohttp` 的 `session.request()`，例如 `timeout=aiohttp.ClientTimeout(total=10)`。 |

## 方法命名規則

| 方法 | 用途 |
|---|---|
| `describe_<資料集>()` | 資料集說明：欄位、來源、更新頻率 |
| `latest_<資料集>()` | 最新一筆／最新快照 |
| `history_<資料集>(from_=…, to=…, cursor=…)` | 歷史資料，分頁用 `cursor` |
| `sites_<資料集>()` | 測站／地點清單 |
| `download_index_<資料集>()` | 可下載的月份清單 |
| `download_<資料集>(month="YYYY-MM")` | 下載該月份的 `.csv.gz` 原始檔（回傳 `Download`） |

Python 保留字會加底線：查詢參數 `from` 在方法裡寫成 `from_`。

## 通用方法

| 方法 | HTTP | 回傳 |
|---|---|---|
| `get_token(body)` | `POST /auth/token` | `models.Token` |
| `get_embed_code(slug, county=…, theme=…, width=…, height=…)` | `GET /components/{slug}/embed` | `Any` |
| `list_datasets()` | `GET /datasets` | `list[models.DatasetSummary]` |

**`get_token`**

| 參數 | 型別 | 必填 |
|---|---|---|
| `body` | `models.GetTokenBody \| dict[str, Any]` | 是 |

**`get_embed_code`**

| 參數 | 型別 | 必填 |
|---|---|---|
| `slug` | `str` | 是 |
| `county` | `str` |  |
| `theme` | `Literal['light', 'dark']` |  |
| `width` | `int` |  |
| `height` | `int` |  |

## 資料集目錄

- **天氣 weather**：[`climate`](#climate), [`cloud_layer`](#cloud_layer), [`county_forecast`](#county_forecast), [`health_weather`](#health_weather), [`marine_obs`](#marine_obs), [`radar_image`](#radar_image), [`radar_layer`](#radar_layer), [`rain_obs`](#rain_obs), [`satellite_image`](#satellite_image), [`sun_moon`](#sun_moon), [`tide_forecast`](#tide_forecast), [`town_forecast`](#town_forecast), [`town_forecast_week`](#town_forecast_week), [`uv_obs`](#uv_obs), [`weather_advisory`](#weather_advisory), [`weather_obs`](#weather_obs), [`weather_warning`](#weather_warning), [`wind_layer`](#wind_layer)
- **環境 environment**：[`aqi_forecast`](#aqi_forecast), [`aqi_obs`](#aqi_obs), [`reservoir_obs`](#reservoir_obs), [`river_level`](#river_level), [`river_quality`](#river_quality), [`waste`](#waste), [`water_outage`](#water_outage), [`water_outage_taipei`](#water_outage_taipei)
- **災害 disaster**：[`debris_alert`](#debris_alert), [`disaster_alert`](#disaster_alert), [`earthquake`](#earthquake), [`earthquake_local`](#earthquake_local), [`fire_incident`](#fire_incident), [`flood_sensor`](#flood_sensor), [`tsunami`](#tsunami), [`typhoon_track`](#typhoon_track), [`typhoon_warning`](#typhoon_warning), [`work_closure`](#work_closure)
- **能源 energy**：[`fuel_price`](#fuel_price), [`fuel_station`](#fuel_station), [`power_gen`](#power_gen), [`power_load`](#power_load), [`power_outage`](#power_outage), [`power_peak_daily`](#power_peak_daily), [`power_region`](#power_region), [`power_sales`](#power_sales), [`power_supply_daily`](#power_supply_daily), [`power_supply_forecast`](#power_supply_forecast), [`renewable_month`](#renewable_month)
- **交通 transport**：[`bike_availability`](#bike_availability), [`bus_stop`](#bus_stop), [`car_park`](#car_park), [`ev_live`](#ev_live), [`flight`](#flight), [`freeway_traffic`](#freeway_traffic), [`rail_alert`](#rail_alert), [`tra_live`](#tra_live), [`traffic_accident`](#traffic_accident)
- **經濟 economy**：[`building_permit`](#building_permit), [`econ_indicator`](#econ_indicator), [`foreign_resident`](#foreign_resident), [`income_town`](#income_town), [`industry_stat`](#industry_stat), [`market_daily`](#market_daily), [`occ_injury`](#occ_injury), [`parental_leave`](#parental_leave), [`real_estate`](#real_estate), [`tax_revenue`](#tax_revenue), [`trade`](#trade), [`unemp_county`](#unemp_county), [`visitor_arrival`](#visitor_arrival), [`wage_month`](#wage_month)
- **農業 agriculture**：[`crop_output`](#crop_output), [`farm_price`](#farm_price), [`fishery`](#fishery), [`food_rejection`](#food_rejection), [`hog_trade`](#hog_trade), [`poultry_price`](#poultry_price), [`shelter`](#shelter), [`shelter_animal`](#shelter_animal), [`shelter_report`](#shelter_report), [`shelter_stats`](#shelter_stats)
- **健康 health**：[`aed`](#aed), [`cancer_incidence`](#cancer_incidence), [`death_cause`](#death_cause), [`dengue_daily`](#dengue_daily), [`drug_claim`](#drug_claim), [`er_crowding`](#er_crowding), [`home_care`](#home_care), [`imaging_device`](#imaging_device), [`ltc_facility`](#ltc_facility), [`medical_facility`](#medical_facility), [`nhi_indicator`](#nhi_indicator), [`nhi_visit`](#nhi_visit), [`self_pay_item`](#self_pay_item)
- **社會 society**：[`crime_month`](#crime_month), [`election`](#election), [`election_live`](#election_live), [`low_income`](#low_income), [`population_year`](#population_year), [`protection_case`](#protection_case), [`referendum`](#referendum), [`vital_month`](#vital_month), [`welfare_facility`](#welfare_facility)
- **設施 facilities**：[`childcare_center`](#childcare_center), [`library`](#library), [`public_toilet`](#public_toilet), [`school`](#school), [`school_students`](#school_students), [`sports_venue`](#sports_venue), [`tourism_attraction`](#tourism_attraction), [`tourism_hotel`](#tourism_hotel)

## 天氣 weather

### climate

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_climate()` | `GET /datasets/climate` | `models.DescribeClimateData` |
| `latest_climate(site=…, format=…)` | `GET /datasets/climate/latest` | `list[models.Climate]` |
| `history_climate(site=…, from_=…, to=…, cursor=…, format=…)` | `GET /datasets/climate/history` | `list[models.Climate]` |
| `sites_climate(format=…)` | `GET /datasets/climate/sites` | `list[models.ClimateSite]` |
| `download_index_climate()` | `GET /downloads/climate/index.json` | `models.DownloadIndex` |
| `download_climate(month)` | `GET /downloads/climate/{month}.csv.gz` | `Any` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `site` | `str` | latest, history |
| `format` | `Literal['json', 'csv']` | latest, history, sites |
| `from_` | `str` | history |
| `to` | `str` | history |
| `cursor` | `str` | history |
| `month` | `str` | download |

### cloud_layer

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_cloud_layer()` | `GET /datasets/cloud_layer` | `models.DescribeCloudLayerData` |
| `latest_cloud_layer(format=…)` | `GET /datasets/cloud_layer/latest` | `list[models.CloudLayer]` |
| `history_cloud_layer(from_=…, to=…, cursor=…, format=…)` | `GET /datasets/cloud_layer/history` | `list[models.CloudLayer]` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `format` | `Literal['json', 'csv']` | latest, history |
| `from_` | `str` | history |
| `to` | `str` | history |
| `cursor` | `str` | history |

### county_forecast

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_county_forecast()` | `GET /datasets/county_forecast` | `models.DescribeCountyForecastData` |
| `latest_county_forecast(county=…, format=…)` | `GET /datasets/county_forecast/latest` | `list[models.CountyForecast]` |
| `history_county_forecast(county=…, from_=…, to=…, cursor=…, format=…)` | `GET /datasets/county_forecast/history` | `list[models.CountyForecast]` |
| `download_index_county_forecast()` | `GET /downloads/county_forecast/index.json` | `models.DownloadIndex` |
| `download_county_forecast(month)` | `GET /downloads/county_forecast/{month}.csv.gz` | `Any` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `county` | `str` | latest, history |
| `format` | `Literal['json', 'csv']` | latest, history |
| `from_` | `str` | history |
| `to` | `str` | history |
| `cursor` | `str` | history |
| `month` | `str` | download |

### health_weather

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_health_weather()` | `GET /datasets/health_weather` | `models.DescribeHealthWeatherData` |
| `latest_health_weather(county=…, site=…, cursor=…, format=…)` | `GET /datasets/health_weather/latest` | `list[models.HealthWeatherNow]` |
| `sites_health_weather(county=…, format=…)` | `GET /datasets/health_weather/sites` | `list[models.HealthWeatherSite]` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `county` | `str` | latest, sites |
| `site` | `str` | latest |
| `cursor` | `str` | latest |
| `format` | `Literal['json', 'csv']` | latest, sites |

### marine_obs

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_marine_obs()` | `GET /datasets/marine_obs` | `models.DescribeMarineObsData` |
| `latest_marine_obs(county=…, site=…, format=…)` | `GET /datasets/marine_obs/latest` | `list[models.MarineObs]` |
| `history_marine_obs(county=…, site=…, from_=…, to=…, cursor=…, format=…)` | `GET /datasets/marine_obs/history` | `list[models.MarineObs]` |
| `sites_marine_obs(county=…, format=…)` | `GET /datasets/marine_obs/sites` | `list[models.MarineObsSite]` |
| `download_index_marine_obs()` | `GET /downloads/marine_obs/index.json` | `models.DownloadIndex` |
| `download_marine_obs(month)` | `GET /downloads/marine_obs/{month}.csv.gz` | `Any` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `county` | `str` | latest, history, sites |
| `site` | `str` | latest, history |
| `format` | `Literal['json', 'csv']` | latest, history, sites |
| `from_` | `str` | history |
| `to` | `str` | history |
| `cursor` | `str` | history |
| `month` | `str` | download |

### radar_image

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_radar_image()` | `GET /datasets/radar_image` | `models.DescribeRadarImageData` |
| `latest_radar_image(format=…)` | `GET /datasets/radar_image/latest` | `list[models.RadarImage]` |
| `history_radar_image(from_=…, to=…, cursor=…, format=…)` | `GET /datasets/radar_image/history` | `list[models.RadarImage]` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `format` | `Literal['json', 'csv']` | latest, history |
| `from_` | `str` | history |
| `to` | `str` | history |
| `cursor` | `str` | history |

### radar_layer

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_radar_layer()` | `GET /datasets/radar_layer` | `models.DescribeRadarLayerData` |
| `latest_radar_layer(format=…)` | `GET /datasets/radar_layer/latest` | `list[models.RadarLayer]` |
| `history_radar_layer(from_=…, to=…, cursor=…, format=…)` | `GET /datasets/radar_layer/history` | `list[models.RadarLayer]` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `format` | `Literal['json', 'csv']` | latest, history |
| `from_` | `str` | history |
| `to` | `str` | history |
| `cursor` | `str` | history |

### rain_obs

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_rain_obs()` | `GET /datasets/rain_obs` | `models.DescribeRainObsData` |
| `latest_rain_obs(county=…, site=…, format=…)` | `GET /datasets/rain_obs/latest` | `list[models.RainObs]` |
| `history_rain_obs(county=…, site=…, from_=…, to=…, cursor=…, format=…)` | `GET /datasets/rain_obs/history` | `list[models.RainObs]` |
| `sites_rain_obs(county=…, format=…)` | `GET /datasets/rain_obs/sites` | `list[models.RainObsSite]` |
| `download_index_rain_obs()` | `GET /downloads/rain_obs/index.json` | `models.DownloadIndex` |
| `download_rain_obs(month)` | `GET /downloads/rain_obs/{month}.csv.gz` | `Any` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `county` | `str` | latest, history, sites |
| `site` | `str` | latest, history |
| `format` | `Literal['json', 'csv']` | latest, history, sites |
| `from_` | `str` | history |
| `to` | `str` | history |
| `cursor` | `str` | history |
| `month` | `str` | download |

### satellite_image

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_satellite_image()` | `GET /datasets/satellite_image` | `models.DescribeSatelliteImageData` |
| `latest_satellite_image(format=…)` | `GET /datasets/satellite_image/latest` | `list[models.SatelliteImage]` |
| `history_satellite_image(from_=…, to=…, cursor=…, format=…)` | `GET /datasets/satellite_image/history` | `list[models.SatelliteImage]` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `format` | `Literal['json', 'csv']` | latest, history |
| `from_` | `str` | history |
| `to` | `str` | history |
| `cursor` | `str` | history |

### sun_moon

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_sun_moon()` | `GET /datasets/sun_moon` | `models.DescribeSunMoonData` |
| `latest_sun_moon(county=…, format=…)` | `GET /datasets/sun_moon/latest` | `list[models.SunMoon]` |
| `history_sun_moon(county=…, from_=…, to=…, cursor=…, format=…)` | `GET /datasets/sun_moon/history` | `list[models.SunMoon]` |
| `download_index_sun_moon()` | `GET /downloads/sun_moon/index.json` | `models.DownloadIndex` |
| `download_sun_moon(month)` | `GET /downloads/sun_moon/{month}.csv.gz` | `Any` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `county` | `str` | latest, history |
| `format` | `Literal['json', 'csv']` | latest, history |
| `from_` | `str` | history |
| `to` | `str` | history |
| `cursor` | `str` | history |
| `month` | `str` | download |

### tide_forecast

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_tide_forecast()` | `GET /datasets/tide_forecast` | `models.DescribeTideForecastData` |
| `latest_tide_forecast(county=…, site=…, cursor=…, format=…)` | `GET /datasets/tide_forecast/latest` | `list[models.TideForecastNow]` |
| `sites_tide_forecast(county=…, format=…)` | `GET /datasets/tide_forecast/sites` | `list[models.TideForecastSite]` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `county` | `str` | latest, sites |
| `site` | `str` | latest |
| `cursor` | `str` | latest |
| `format` | `Literal['json', 'csv']` | latest, sites |

### town_forecast

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_town_forecast()` | `GET /datasets/town_forecast` | `models.DescribeTownForecastData` |
| `latest_town_forecast(county=…, site=…, cursor=…, format=…)` | `GET /datasets/town_forecast/latest` | `list[models.TownForecastNow]` |
| `sites_town_forecast(county=…, format=…)` | `GET /datasets/town_forecast/sites` | `list[models.TownForecastSite]` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `county` | `str` | latest, sites |
| `site` | `str` | latest |
| `cursor` | `str` | latest |
| `format` | `Literal['json', 'csv']` | latest, sites |

### town_forecast_week

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_town_forecast_week()` | `GET /datasets/town_forecast_week` | `models.DescribeTownForecastWeekData` |
| `latest_town_forecast_week(county=…, site=…, cursor=…, format=…)` | `GET /datasets/town_forecast_week/latest` | `list[models.TownForecastWeekNow]` |
| `sites_town_forecast_week(county=…, format=…)` | `GET /datasets/town_forecast_week/sites` | `list[models.TownForecastWeekSite]` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `county` | `str` | latest, sites |
| `site` | `str` | latest |
| `cursor` | `str` | latest |
| `format` | `Literal['json', 'csv']` | latest, sites |

### uv_obs

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_uv_obs()` | `GET /datasets/uv_obs` | `models.DescribeUvObsData` |
| `latest_uv_obs(county=…, site=…, format=…)` | `GET /datasets/uv_obs/latest` | `list[models.UvObs]` |
| `history_uv_obs(county=…, site=…, from_=…, to=…, cursor=…, format=…)` | `GET /datasets/uv_obs/history` | `list[models.UvObs]` |
| `sites_uv_obs(county=…, format=…)` | `GET /datasets/uv_obs/sites` | `list[models.UvObsSite]` |
| `download_index_uv_obs()` | `GET /downloads/uv_obs/index.json` | `models.DownloadIndex` |
| `download_uv_obs(month)` | `GET /downloads/uv_obs/{month}.csv.gz` | `Any` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `county` | `str` | latest, history, sites |
| `site` | `str` | latest, history |
| `format` | `Literal['json', 'csv']` | latest, history, sites |
| `from_` | `str` | history |
| `to` | `str` | history |
| `cursor` | `str` | history |
| `month` | `str` | download |

### weather_advisory

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_weather_advisory()` | `GET /datasets/weather_advisory` | `models.DescribeWeatherAdvisoryData` |
| `latest_weather_advisory(format=…)` | `GET /datasets/weather_advisory/latest` | `list[models.WeatherAdvisory]` |
| `history_weather_advisory(from_=…, to=…, cursor=…, format=…)` | `GET /datasets/weather_advisory/history` | `list[models.WeatherAdvisory]` |
| `download_index_weather_advisory()` | `GET /downloads/weather_advisory/index.json` | `models.DownloadIndex` |
| `download_weather_advisory(month)` | `GET /downloads/weather_advisory/{month}.csv.gz` | `Any` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `format` | `Literal['json', 'csv']` | latest, history |
| `from_` | `str` | history |
| `to` | `str` | history |
| `cursor` | `str` | history |
| `month` | `str` | download |

### weather_obs

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_weather_obs()` | `GET /datasets/weather_obs` | `models.DescribeWeatherObsData` |
| `latest_weather_obs(county=…, site=…, format=…)` | `GET /datasets/weather_obs/latest` | `list[models.WeatherObs]` |
| `history_weather_obs(county=…, site=…, from_=…, to=…, cursor=…, format=…)` | `GET /datasets/weather_obs/history` | `list[models.WeatherObs]` |
| `sites_weather_obs(county=…, format=…)` | `GET /datasets/weather_obs/sites` | `list[models.WeatherObsSite]` |
| `download_index_weather_obs()` | `GET /downloads/weather_obs/index.json` | `models.DownloadIndex` |
| `download_weather_obs(month)` | `GET /downloads/weather_obs/{month}.csv.gz` | `Any` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `county` | `str` | latest, history, sites |
| `site` | `str` | latest, history |
| `format` | `Literal['json', 'csv']` | latest, history, sites |
| `from_` | `str` | history |
| `to` | `str` | history |
| `cursor` | `str` | history |
| `month` | `str` | download |

### weather_warning

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_weather_warning()` | `GET /datasets/weather_warning` | `models.DescribeWeatherWarningData` |
| `latest_weather_warning(county=…, format=…)` | `GET /datasets/weather_warning/latest` | `list[models.WeatherWarning]` |
| `history_weather_warning(county=…, from_=…, to=…, cursor=…, format=…)` | `GET /datasets/weather_warning/history` | `list[models.WeatherWarning]` |
| `download_index_weather_warning()` | `GET /downloads/weather_warning/index.json` | `models.DownloadIndex` |
| `download_weather_warning(month)` | `GET /downloads/weather_warning/{month}.csv.gz` | `Any` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `county` | `str` | latest, history |
| `format` | `Literal['json', 'csv']` | latest, history |
| `from_` | `str` | history |
| `to` | `str` | history |
| `cursor` | `str` | history |
| `month` | `str` | download |

### wind_layer

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_wind_layer()` | `GET /datasets/wind_layer` | `models.DescribeWindLayerData` |
| `latest_wind_layer(format=…)` | `GET /datasets/wind_layer/latest` | `list[models.WindLayer]` |
| `history_wind_layer(from_=…, to=…, cursor=…, format=…)` | `GET /datasets/wind_layer/history` | `list[models.WindLayer]` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `format` | `Literal['json', 'csv']` | latest, history |
| `from_` | `str` | history |
| `to` | `str` | history |
| `cursor` | `str` | history |

## 環境 environment

### aqi_forecast

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_aqi_forecast()` | `GET /datasets/aqi_forecast` | `models.DescribeAqiForecastData` |
| `latest_aqi_forecast(format=…)` | `GET /datasets/aqi_forecast/latest` | `list[models.AqiForecast]` |
| `history_aqi_forecast(from_=…, to=…, cursor=…, format=…)` | `GET /datasets/aqi_forecast/history` | `list[models.AqiForecast]` |
| `download_index_aqi_forecast()` | `GET /downloads/aqi_forecast/index.json` | `models.DownloadIndex` |
| `download_aqi_forecast(month)` | `GET /downloads/aqi_forecast/{month}.csv.gz` | `Any` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `format` | `Literal['json', 'csv']` | latest, history |
| `from_` | `str` | history |
| `to` | `str` | history |
| `cursor` | `str` | history |
| `month` | `str` | download |

### aqi_obs

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_aqi_obs()` | `GET /datasets/aqi_obs` | `models.DescribeAqiObsData` |
| `latest_aqi_obs(county=…, site=…, format=…)` | `GET /datasets/aqi_obs/latest` | `list[models.AqiObs]` |
| `history_aqi_obs(county=…, site=…, from_=…, to=…, cursor=…, format=…)` | `GET /datasets/aqi_obs/history` | `list[models.AqiObs]` |
| `sites_aqi_obs(county=…, format=…)` | `GET /datasets/aqi_obs/sites` | `list[models.AqiObsSite]` |
| `download_index_aqi_obs()` | `GET /downloads/aqi_obs/index.json` | `models.DownloadIndex` |
| `download_aqi_obs(month)` | `GET /downloads/aqi_obs/{month}.csv.gz` | `Any` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `county` | `str` | latest, history, sites |
| `site` | `str` | latest, history |
| `format` | `Literal['json', 'csv']` | latest, history, sites |
| `from_` | `str` | history |
| `to` | `str` | history |
| `cursor` | `str` | history |
| `month` | `str` | download |

### reservoir_obs

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_reservoir_obs()` | `GET /datasets/reservoir_obs` | `models.DescribeReservoirObsData` |
| `latest_reservoir_obs(county=…, site=…, format=…)` | `GET /datasets/reservoir_obs/latest` | `list[models.ReservoirObs]` |
| `history_reservoir_obs(county=…, site=…, from_=…, to=…, cursor=…, format=…)` | `GET /datasets/reservoir_obs/history` | `list[models.ReservoirObs]` |
| `sites_reservoir_obs(county=…, format=…)` | `GET /datasets/reservoir_obs/sites` | `list[models.ReservoirObsSite]` |
| `download_index_reservoir_obs()` | `GET /downloads/reservoir_obs/index.json` | `models.DownloadIndex` |
| `download_reservoir_obs(month)` | `GET /downloads/reservoir_obs/{month}.csv.gz` | `Any` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `county` | `str` | latest, history, sites |
| `site` | `str` | latest, history |
| `format` | `Literal['json', 'csv']` | latest, history, sites |
| `from_` | `str` | history |
| `to` | `str` | history |
| `cursor` | `str` | history |
| `month` | `str` | download |

### river_level

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_river_level()` | `GET /datasets/river_level` | `models.DescribeRiverLevelData` |
| `latest_river_level(county=…, site=…, format=…)` | `GET /datasets/river_level/latest` | `list[models.RiverLevel]` |
| `history_river_level(county=…, site=…, from_=…, to=…, cursor=…, format=…)` | `GET /datasets/river_level/history` | `list[models.RiverLevel]` |
| `sites_river_level(county=…, format=…)` | `GET /datasets/river_level/sites` | `list[models.RiverLevelSite]` |
| `download_index_river_level()` | `GET /downloads/river_level/index.json` | `models.DownloadIndex` |
| `download_river_level(month)` | `GET /downloads/river_level/{month}.csv.gz` | `Any` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `county` | `str` | latest, history, sites |
| `site` | `str` | latest, history |
| `format` | `Literal['json', 'csv']` | latest, history, sites |
| `from_` | `str` | history |
| `to` | `str` | history |
| `cursor` | `str` | history |
| `month` | `str` | download |

### river_quality

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_river_quality()` | `GET /datasets/river_quality` | `models.DescribeRiverQualityData` |
| `latest_river_quality(county=…, site=…, format=…)` | `GET /datasets/river_quality/latest` | `list[models.RiverQuality]` |
| `history_river_quality(county=…, site=…, from_=…, to=…, cursor=…, format=…)` | `GET /datasets/river_quality/history` | `list[models.RiverQuality]` |
| `sites_river_quality(county=…, format=…)` | `GET /datasets/river_quality/sites` | `list[models.RiverQualitySite]` |
| `download_index_river_quality()` | `GET /downloads/river_quality/index.json` | `models.DownloadIndex` |
| `download_river_quality(month)` | `GET /downloads/river_quality/{month}.csv.gz` | `Any` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `county` | `str` | latest, history, sites |
| `site` | `str` | latest, history |
| `format` | `Literal['json', 'csv']` | latest, history, sites |
| `from_` | `str` | history |
| `to` | `str` | history |
| `cursor` | `str` | history |
| `month` | `str` | download |

### waste

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_waste()` | `GET /datasets/waste` | `models.DescribeWasteData` |
| `latest_waste(county=…, format=…)` | `GET /datasets/waste/latest` | `list[models.Waste]` |
| `history_waste(county=…, from_=…, to=…, cursor=…, format=…)` | `GET /datasets/waste/history` | `list[models.Waste]` |
| `download_index_waste()` | `GET /downloads/waste/index.json` | `models.DownloadIndex` |
| `download_waste(month)` | `GET /downloads/waste/{month}.csv.gz` | `Any` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `county` | `str` | latest, history |
| `format` | `Literal['json', 'csv']` | latest, history |
| `from_` | `str` | history |
| `to` | `str` | history |
| `cursor` | `str` | history |
| `month` | `str` | download |

### water_outage

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_water_outage()` | `GET /datasets/water_outage` | `models.DescribeWaterOutageData` |
| `latest_water_outage(county=…, format=…)` | `GET /datasets/water_outage/latest` | `list[models.WaterOutage]` |
| `history_water_outage(county=…, from_=…, to=…, cursor=…, format=…)` | `GET /datasets/water_outage/history` | `list[models.WaterOutage]` |
| `download_index_water_outage()` | `GET /downloads/water_outage/index.json` | `models.DownloadIndex` |
| `download_water_outage(month)` | `GET /downloads/water_outage/{month}.csv.gz` | `Any` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `county` | `str` | latest, history |
| `format` | `Literal['json', 'csv']` | latest, history |
| `from_` | `str` | history |
| `to` | `str` | history |
| `cursor` | `str` | history |
| `month` | `str` | download |

### water_outage_taipei

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_water_outage_taipei()` | `GET /datasets/water_outage_taipei` | `models.DescribeWaterOutageTaipeiData` |
| `latest_water_outage_taipei(county=…, format=…)` | `GET /datasets/water_outage_taipei/latest` | `list[models.WaterOutageTaipei]` |
| `history_water_outage_taipei(county=…, from_=…, to=…, cursor=…, format=…)` | `GET /datasets/water_outage_taipei/history` | `list[models.WaterOutageTaipei]` |
| `download_index_water_outage_taipei()` | `GET /downloads/water_outage_taipei/index.json` | `models.DownloadIndex` |
| `download_water_outage_taipei(month)` | `GET /downloads/water_outage_taipei/{month}.csv.gz` | `Any` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `county` | `str` | latest, history |
| `format` | `Literal['json', 'csv']` | latest, history |
| `from_` | `str` | history |
| `to` | `str` | history |
| `cursor` | `str` | history |
| `month` | `str` | download |

## 災害 disaster

### debris_alert

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_debris_alert()` | `GET /datasets/debris_alert` | `models.DescribeDebrisAlertData` |
| `latest_debris_alert(county=…, format=…)` | `GET /datasets/debris_alert/latest` | `list[models.DebrisAlert]` |
| `history_debris_alert(county=…, from_=…, to=…, cursor=…, format=…)` | `GET /datasets/debris_alert/history` | `list[models.DebrisAlert]` |
| `download_index_debris_alert()` | `GET /downloads/debris_alert/index.json` | `models.DownloadIndex` |
| `download_debris_alert(month)` | `GET /downloads/debris_alert/{month}.csv.gz` | `Any` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `county` | `str` | latest, history |
| `format` | `Literal['json', 'csv']` | latest, history |
| `from_` | `str` | history |
| `to` | `str` | history |
| `cursor` | `str` | history |
| `month` | `str` | download |

### disaster_alert

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_disaster_alert()` | `GET /datasets/disaster_alert` | `models.DescribeDisasterAlertData` |
| `latest_disaster_alert(county=…, format=…)` | `GET /datasets/disaster_alert/latest` | `list[models.DisasterAlert]` |
| `history_disaster_alert(county=…, from_=…, to=…, cursor=…, format=…)` | `GET /datasets/disaster_alert/history` | `list[models.DisasterAlert]` |
| `download_index_disaster_alert()` | `GET /downloads/disaster_alert/index.json` | `models.DownloadIndex` |
| `download_disaster_alert(month)` | `GET /downloads/disaster_alert/{month}.csv.gz` | `Any` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `county` | `str` | latest, history |
| `format` | `Literal['json', 'csv']` | latest, history |
| `from_` | `str` | history |
| `to` | `str` | history |
| `cursor` | `str` | history |
| `month` | `str` | download |

### earthquake

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_earthquake()` | `GET /datasets/earthquake` | `models.DescribeEarthquakeData` |
| `latest_earthquake(format=…)` | `GET /datasets/earthquake/latest` | `list[models.Earthquake]` |
| `history_earthquake(from_=…, to=…, cursor=…, format=…)` | `GET /datasets/earthquake/history` | `list[models.Earthquake]` |
| `download_index_earthquake()` | `GET /downloads/earthquake/index.json` | `models.DownloadIndex` |
| `download_earthquake(month)` | `GET /downloads/earthquake/{month}.csv.gz` | `Any` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `format` | `Literal['json', 'csv']` | latest, history |
| `from_` | `str` | history |
| `to` | `str` | history |
| `cursor` | `str` | history |
| `month` | `str` | download |

### earthquake_local

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_earthquake_local()` | `GET /datasets/earthquake_local` | `models.DescribeEarthquakeLocalData` |
| `latest_earthquake_local(format=…)` | `GET /datasets/earthquake_local/latest` | `list[models.EarthquakeLocal]` |
| `history_earthquake_local(from_=…, to=…, cursor=…, format=…)` | `GET /datasets/earthquake_local/history` | `list[models.EarthquakeLocal]` |
| `download_index_earthquake_local()` | `GET /downloads/earthquake_local/index.json` | `models.DownloadIndex` |
| `download_earthquake_local(month)` | `GET /downloads/earthquake_local/{month}.csv.gz` | `Any` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `format` | `Literal['json', 'csv']` | latest, history |
| `from_` | `str` | history |
| `to` | `str` | history |
| `cursor` | `str` | history |
| `month` | `str` | download |

### fire_incident

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_fire_incident()` | `GET /datasets/fire_incident` | `models.DescribeFireIncidentData` |
| `latest_fire_incident(county=…, format=…)` | `GET /datasets/fire_incident/latest` | `list[models.FireIncident]` |
| `history_fire_incident(county=…, from_=…, to=…, cursor=…, format=…)` | `GET /datasets/fire_incident/history` | `list[models.FireIncident]` |
| `download_index_fire_incident()` | `GET /downloads/fire_incident/index.json` | `models.DownloadIndex` |
| `download_fire_incident(month)` | `GET /downloads/fire_incident/{month}.csv.gz` | `Any` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `county` | `str` | latest, history |
| `format` | `Literal['json', 'csv']` | latest, history |
| `from_` | `str` | history |
| `to` | `str` | history |
| `cursor` | `str` | history |
| `month` | `str` | download |

### flood_sensor

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_flood_sensor()` | `GET /datasets/flood_sensor` | `models.DescribeFloodSensorData` |
| `latest_flood_sensor(county=…, site=…, format=…)` | `GET /datasets/flood_sensor/latest` | `list[models.FloodSensor]` |
| `history_flood_sensor(county=…, site=…, from_=…, to=…, cursor=…, format=…)` | `GET /datasets/flood_sensor/history` | `list[models.FloodSensor]` |
| `sites_flood_sensor(county=…, format=…)` | `GET /datasets/flood_sensor/sites` | `list[models.FloodSensorSite]` |
| `download_index_flood_sensor()` | `GET /downloads/flood_sensor/index.json` | `models.DownloadIndex` |
| `download_flood_sensor(month)` | `GET /downloads/flood_sensor/{month}.csv.gz` | `Any` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `county` | `str` | latest, history, sites |
| `site` | `str` | latest, history |
| `format` | `Literal['json', 'csv']` | latest, history, sites |
| `from_` | `str` | history |
| `to` | `str` | history |
| `cursor` | `str` | history |
| `month` | `str` | download |

### tsunami

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_tsunami()` | `GET /datasets/tsunami` | `models.DescribeTsunamiData` |
| `latest_tsunami(format=…)` | `GET /datasets/tsunami/latest` | `list[models.Tsunami]` |
| `history_tsunami(from_=…, to=…, cursor=…, format=…)` | `GET /datasets/tsunami/history` | `list[models.Tsunami]` |
| `download_index_tsunami()` | `GET /downloads/tsunami/index.json` | `models.DownloadIndex` |
| `download_tsunami(month)` | `GET /downloads/tsunami/{month}.csv.gz` | `Any` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `format` | `Literal['json', 'csv']` | latest, history |
| `from_` | `str` | history |
| `to` | `str` | history |
| `cursor` | `str` | history |
| `month` | `str` | download |

### typhoon_track

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_typhoon_track()` | `GET /datasets/typhoon_track` | `models.DescribeTyphoonTrackData` |
| `latest_typhoon_track(format=…)` | `GET /datasets/typhoon_track/latest` | `list[models.TyphoonTrack]` |
| `history_typhoon_track(from_=…, to=…, cursor=…, format=…)` | `GET /datasets/typhoon_track/history` | `list[models.TyphoonTrack]` |
| `download_index_typhoon_track()` | `GET /downloads/typhoon_track/index.json` | `models.DownloadIndex` |
| `download_typhoon_track(month)` | `GET /downloads/typhoon_track/{month}.csv.gz` | `Any` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `format` | `Literal['json', 'csv']` | latest, history |
| `from_` | `str` | history |
| `to` | `str` | history |
| `cursor` | `str` | history |
| `month` | `str` | download |

### typhoon_warning

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_typhoon_warning()` | `GET /datasets/typhoon_warning` | `models.DescribeTyphoonWarningData` |
| `latest_typhoon_warning(format=…)` | `GET /datasets/typhoon_warning/latest` | `list[models.TyphoonWarning]` |
| `history_typhoon_warning(from_=…, to=…, cursor=…, format=…)` | `GET /datasets/typhoon_warning/history` | `list[models.TyphoonWarning]` |
| `download_index_typhoon_warning()` | `GET /downloads/typhoon_warning/index.json` | `models.DownloadIndex` |
| `download_typhoon_warning(month)` | `GET /downloads/typhoon_warning/{month}.csv.gz` | `Any` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `format` | `Literal['json', 'csv']` | latest, history |
| `from_` | `str` | history |
| `to` | `str` | history |
| `cursor` | `str` | history |
| `month` | `str` | download |

### work_closure

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_work_closure()` | `GET /datasets/work_closure` | `models.DescribeWorkClosureData` |
| `latest_work_closure(county=…, format=…)` | `GET /datasets/work_closure/latest` | `list[models.WorkClosure]` |
| `history_work_closure(county=…, from_=…, to=…, cursor=…, format=…)` | `GET /datasets/work_closure/history` | `list[models.WorkClosure]` |
| `download_index_work_closure()` | `GET /downloads/work_closure/index.json` | `models.DownloadIndex` |
| `download_work_closure(month)` | `GET /downloads/work_closure/{month}.csv.gz` | `Any` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `county` | `str` | latest, history |
| `format` | `Literal['json', 'csv']` | latest, history |
| `from_` | `str` | history |
| `to` | `str` | history |
| `cursor` | `str` | history |
| `month` | `str` | download |

## 能源 energy

### fuel_price

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_fuel_price()` | `GET /datasets/fuel_price` | `models.DescribeFuelPriceData` |
| `latest_fuel_price(format=…)` | `GET /datasets/fuel_price/latest` | `list[models.FuelPrice]` |
| `history_fuel_price(from_=…, to=…, cursor=…, format=…)` | `GET /datasets/fuel_price/history` | `list[models.FuelPrice]` |
| `download_index_fuel_price()` | `GET /downloads/fuel_price/index.json` | `models.DownloadIndex` |
| `download_fuel_price(month)` | `GET /downloads/fuel_price/{month}.csv.gz` | `Any` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `format` | `Literal['json', 'csv']` | latest, history |
| `from_` | `str` | history |
| `to` | `str` | history |
| `cursor` | `str` | history |
| `month` | `str` | download |

### fuel_station

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_fuel_station()` | `GET /datasets/fuel_station` | `models.DescribeFuelStationData` |
| `latest_fuel_station(county=…, cursor=…, format=…)` | `GET /datasets/fuel_station/latest` | `list[models.FuelStation]` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `county` | `str` | latest |
| `cursor` | `str` | latest |
| `format` | `Literal['json', 'csv']` | latest |

### power_gen

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_power_gen()` | `GET /datasets/power_gen` | `models.DescribePowerGenData` |
| `latest_power_gen(county=…, site=…, format=…)` | `GET /datasets/power_gen/latest` | `list[models.PowerGen]` |
| `history_power_gen(county=…, site=…, from_=…, to=…, cursor=…, format=…)` | `GET /datasets/power_gen/history` | `list[models.PowerGen]` |
| `sites_power_gen(county=…, format=…)` | `GET /datasets/power_gen/sites` | `list[models.PowerGenSite]` |
| `download_index_power_gen()` | `GET /downloads/power_gen/index.json` | `models.DownloadIndex` |
| `download_power_gen(month)` | `GET /downloads/power_gen/{month}.csv.gz` | `Any` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `county` | `str` | latest, history, sites |
| `site` | `str` | latest, history |
| `format` | `Literal['json', 'csv']` | latest, history, sites |
| `from_` | `str` | history |
| `to` | `str` | history |
| `cursor` | `str` | history |
| `month` | `str` | download |

### power_load

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_power_load()` | `GET /datasets/power_load` | `models.DescribePowerLoadData` |
| `latest_power_load(format=…)` | `GET /datasets/power_load/latest` | `list[models.PowerLoad]` |
| `history_power_load(from_=…, to=…, cursor=…, format=…)` | `GET /datasets/power_load/history` | `list[models.PowerLoad]` |
| `download_index_power_load()` | `GET /downloads/power_load/index.json` | `models.DownloadIndex` |
| `download_power_load(month)` | `GET /downloads/power_load/{month}.csv.gz` | `Any` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `format` | `Literal['json', 'csv']` | latest, history |
| `from_` | `str` | history |
| `to` | `str` | history |
| `cursor` | `str` | history |
| `month` | `str` | download |

### power_outage

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_power_outage()` | `GET /datasets/power_outage` | `models.DescribePowerOutageData` |
| `latest_power_outage(county=…, format=…)` | `GET /datasets/power_outage/latest` | `list[models.PowerOutage]` |
| `history_power_outage(county=…, from_=…, to=…, cursor=…, format=…)` | `GET /datasets/power_outage/history` | `list[models.PowerOutage]` |
| `download_index_power_outage()` | `GET /downloads/power_outage/index.json` | `models.DownloadIndex` |
| `download_power_outage(month)` | `GET /downloads/power_outage/{month}.csv.gz` | `Any` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `county` | `str` | latest, history |
| `format` | `Literal['json', 'csv']` | latest, history |
| `from_` | `str` | history |
| `to` | `str` | history |
| `cursor` | `str` | history |
| `month` | `str` | download |

### power_peak_daily

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_power_peak_daily()` | `GET /datasets/power_peak_daily` | `models.DescribePowerPeakDailyData` |
| `latest_power_peak_daily(format=…)` | `GET /datasets/power_peak_daily/latest` | `list[models.PowerPeakDaily]` |
| `history_power_peak_daily(from_=…, to=…, cursor=…, format=…)` | `GET /datasets/power_peak_daily/history` | `list[models.PowerPeakDaily]` |
| `download_index_power_peak_daily()` | `GET /downloads/power_peak_daily/index.json` | `models.DownloadIndex` |
| `download_power_peak_daily(month)` | `GET /downloads/power_peak_daily/{month}.csv.gz` | `Any` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `format` | `Literal['json', 'csv']` | latest, history |
| `from_` | `str` | history |
| `to` | `str` | history |
| `cursor` | `str` | history |
| `month` | `str` | download |

### power_region

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_power_region()` | `GET /datasets/power_region` | `models.DescribePowerRegionData` |
| `latest_power_region(format=…)` | `GET /datasets/power_region/latest` | `list[models.PowerRegion]` |
| `history_power_region(from_=…, to=…, cursor=…, format=…)` | `GET /datasets/power_region/history` | `list[models.PowerRegion]` |
| `download_index_power_region()` | `GET /downloads/power_region/index.json` | `models.DownloadIndex` |
| `download_power_region(month)` | `GET /downloads/power_region/{month}.csv.gz` | `Any` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `format` | `Literal['json', 'csv']` | latest, history |
| `from_` | `str` | history |
| `to` | `str` | history |
| `cursor` | `str` | history |
| `month` | `str` | download |

### power_sales

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_power_sales()` | `GET /datasets/power_sales` | `models.DescribePowerSalesData` |
| `latest_power_sales(county=…, format=…)` | `GET /datasets/power_sales/latest` | `list[models.PowerSales]` |
| `history_power_sales(county=…, from_=…, to=…, cursor=…, format=…)` | `GET /datasets/power_sales/history` | `list[models.PowerSales]` |
| `download_index_power_sales()` | `GET /downloads/power_sales/index.json` | `models.DownloadIndex` |
| `download_power_sales(month)` | `GET /downloads/power_sales/{month}.csv.gz` | `Any` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `county` | `str` | latest, history |
| `format` | `Literal['json', 'csv']` | latest, history |
| `from_` | `str` | history |
| `to` | `str` | history |
| `cursor` | `str` | history |
| `month` | `str` | download |

### power_supply_daily

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_power_supply_daily()` | `GET /datasets/power_supply_daily` | `models.DescribePowerSupplyDailyData` |
| `latest_power_supply_daily(format=…)` | `GET /datasets/power_supply_daily/latest` | `list[models.PowerSupplyDaily]` |
| `history_power_supply_daily(from_=…, to=…, cursor=…, format=…)` | `GET /datasets/power_supply_daily/history` | `list[models.PowerSupplyDaily]` |
| `download_index_power_supply_daily()` | `GET /downloads/power_supply_daily/index.json` | `models.DownloadIndex` |
| `download_power_supply_daily(month)` | `GET /downloads/power_supply_daily/{month}.csv.gz` | `Any` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `format` | `Literal['json', 'csv']` | latest, history |
| `from_` | `str` | history |
| `to` | `str` | history |
| `cursor` | `str` | history |
| `month` | `str` | download |

### power_supply_forecast

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_power_supply_forecast()` | `GET /datasets/power_supply_forecast` | `models.DescribePowerSupplyForecastData` |
| `latest_power_supply_forecast(format=…)` | `GET /datasets/power_supply_forecast/latest` | `list[models.PowerSupplyForecast]` |
| `history_power_supply_forecast(from_=…, to=…, cursor=…, format=…)` | `GET /datasets/power_supply_forecast/history` | `list[models.PowerSupplyForecast]` |
| `download_index_power_supply_forecast()` | `GET /downloads/power_supply_forecast/index.json` | `models.DownloadIndex` |
| `download_power_supply_forecast(month)` | `GET /downloads/power_supply_forecast/{month}.csv.gz` | `Any` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `format` | `Literal['json', 'csv']` | latest, history |
| `from_` | `str` | history |
| `to` | `str` | history |
| `cursor` | `str` | history |
| `month` | `str` | download |

### renewable_month

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_renewable_month()` | `GET /datasets/renewable_month` | `models.DescribeRenewableMonthData` |
| `latest_renewable_month(format=…)` | `GET /datasets/renewable_month/latest` | `list[models.RenewableMonth]` |
| `history_renewable_month(from_=…, to=…, cursor=…, format=…)` | `GET /datasets/renewable_month/history` | `list[models.RenewableMonth]` |
| `download_index_renewable_month()` | `GET /downloads/renewable_month/index.json` | `models.DownloadIndex` |
| `download_renewable_month(month)` | `GET /downloads/renewable_month/{month}.csv.gz` | `Any` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `format` | `Literal['json', 'csv']` | latest, history |
| `from_` | `str` | history |
| `to` | `str` | history |
| `cursor` | `str` | history |
| `month` | `str` | download |

## 交通 transport

### bike_availability

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_bike_availability()` | `GET /datasets/bike_availability` | `models.DescribeBikeAvailabilityData` |
| `latest_bike_availability(county=…, site=…, cursor=…, format=…)` | `GET /datasets/bike_availability/latest` | `list[models.BikeAvailabilityNow]` |
| `history_bike_availability(county=…, site=…, from_=…, to=…, cursor=…, format=…)` | `GET /datasets/bike_availability/history` | `list[models.BikeAvailability]` |
| `sites_bike_availability(county=…, format=…)` | `GET /datasets/bike_availability/sites` | `list[models.BikeAvailabilitySite]` |
| `download_index_bike_availability()` | `GET /downloads/bike_availability/index.json` | `models.DownloadIndex` |
| `download_bike_availability(month)` | `GET /downloads/bike_availability/{month}.csv.gz` | `Any` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `county` | `str` | latest, history, sites |
| `site` | `str` | latest, history |
| `cursor` | `str` | latest, history |
| `format` | `Literal['json', 'csv']` | latest, history, sites |
| `from_` | `str` | history |
| `to` | `str` | history |
| `month` | `str` | download |

### bus_stop

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_bus_stop()` | `GET /datasets/bus_stop` | `models.DescribeBusStopData` |
| `latest_bus_stop(county=…, format=…)` | `GET /datasets/bus_stop/latest` | `list[models.BusStop]` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `county` | `str` | latest |
| `format` | `Literal['json', 'csv']` | latest |

### car_park

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_car_park()` | `GET /datasets/car_park` | `models.DescribeCarParkData` |
| `latest_car_park(county=…, format=…)` | `GET /datasets/car_park/latest` | `list[models.CarPark]` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `county` | `str` | latest |
| `format` | `Literal['json', 'csv']` | latest |

### ev_live

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_ev_live()` | `GET /datasets/ev_live` | `models.DescribeEvLiveData` |
| `latest_ev_live(county=…, site=…, format=…)` | `GET /datasets/ev_live/latest` | `list[models.EvLiveNow]` |
| `history_ev_live(county=…, site=…, from_=…, to=…, cursor=…, format=…)` | `GET /datasets/ev_live/history` | `list[models.EvLive]` |
| `sites_ev_live(county=…, format=…)` | `GET /datasets/ev_live/sites` | `list[models.EvLiveSite]` |
| `download_index_ev_live()` | `GET /downloads/ev_live/index.json` | `models.DownloadIndex` |
| `download_ev_live(month)` | `GET /downloads/ev_live/{month}.csv.gz` | `Any` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `county` | `str` | latest, history, sites |
| `site` | `str` | latest, history |
| `format` | `Literal['json', 'csv']` | latest, history, sites |
| `from_` | `str` | history |
| `to` | `str` | history |
| `cursor` | `str` | history |
| `month` | `str` | download |

### flight

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_flight()` | `GET /datasets/flight` | `models.DescribeFlightData` |
| `latest_flight(county=…, site=…, cursor=…, format=…)` | `GET /datasets/flight/latest` | `list[models.Flight]` |
| `history_flight(county=…, site=…, from_=…, to=…, cursor=…, format=…)` | `GET /datasets/flight/history` | `list[models.Flight]` |
| `sites_flight(county=…, format=…)` | `GET /datasets/flight/sites` | `list[models.FlightSite]` |
| `download_index_flight()` | `GET /downloads/flight/index.json` | `models.DownloadIndex` |
| `download_flight(month)` | `GET /downloads/flight/{month}.csv.gz` | `Any` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `county` | `str` | latest, history, sites |
| `site` | `str` | latest, history |
| `cursor` | `str` | latest, history |
| `format` | `Literal['json', 'csv']` | latest, history, sites |
| `from_` | `str` | history |
| `to` | `str` | history |
| `month` | `str` | download |

### freeway_traffic

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_freeway_traffic()` | `GET /datasets/freeway_traffic` | `models.DescribeFreewayTrafficData` |
| `latest_freeway_traffic(county=…, site=…, format=…)` | `GET /datasets/freeway_traffic/latest` | `list[models.FreewayTraffic]` |
| `history_freeway_traffic(county=…, site=…, from_=…, to=…, cursor=…, format=…)` | `GET /datasets/freeway_traffic/history` | `list[models.FreewayTraffic]` |
| `sites_freeway_traffic(county=…, format=…)` | `GET /datasets/freeway_traffic/sites` | `list[models.FreewayTrafficSite]` |
| `download_index_freeway_traffic()` | `GET /downloads/freeway_traffic/index.json` | `models.DownloadIndex` |
| `download_freeway_traffic(month)` | `GET /downloads/freeway_traffic/{month}.csv.gz` | `Any` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `county` | `str` | latest, history, sites |
| `site` | `str` | latest, history |
| `format` | `Literal['json', 'csv']` | latest, history, sites |
| `from_` | `str` | history |
| `to` | `str` | history |
| `cursor` | `str` | history |
| `month` | `str` | download |

### rail_alert

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_rail_alert()` | `GET /datasets/rail_alert` | `models.DescribeRailAlertData` |
| `latest_rail_alert(format=…)` | `GET /datasets/rail_alert/latest` | `list[models.RailAlert]` |
| `history_rail_alert(from_=…, to=…, cursor=…, format=…)` | `GET /datasets/rail_alert/history` | `list[models.RailAlert]` |
| `download_index_rail_alert()` | `GET /downloads/rail_alert/index.json` | `models.DownloadIndex` |
| `download_rail_alert(month)` | `GET /downloads/rail_alert/{month}.csv.gz` | `Any` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `format` | `Literal['json', 'csv']` | latest, history |
| `from_` | `str` | history |
| `to` | `str` | history |
| `cursor` | `str` | history |
| `month` | `str` | download |

### tra_live

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_tra_live()` | `GET /datasets/tra_live` | `models.DescribeTraLiveData` |
| `latest_tra_live(site=…, format=…)` | `GET /datasets/tra_live/latest` | `list[models.TraLiveNow]` |
| `history_tra_live(site=…, from_=…, to=…, cursor=…, format=…)` | `GET /datasets/tra_live/history` | `list[models.TraLive]` |
| `sites_tra_live(format=…)` | `GET /datasets/tra_live/sites` | `list[models.TraLiveSite]` |
| `download_index_tra_live()` | `GET /downloads/tra_live/index.json` | `models.DownloadIndex` |
| `download_tra_live(month)` | `GET /downloads/tra_live/{month}.csv.gz` | `Any` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `site` | `str` | latest, history |
| `format` | `Literal['json', 'csv']` | latest, history, sites |
| `from_` | `str` | history |
| `to` | `str` | history |
| `cursor` | `str` | history |
| `month` | `str` | download |

### traffic_accident

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_traffic_accident()` | `GET /datasets/traffic_accident` | `models.DescribeTrafficAccidentData` |
| `latest_traffic_accident(county=…, format=…)` | `GET /datasets/traffic_accident/latest` | `list[models.TrafficAccident]` |
| `history_traffic_accident(county=…, from_=…, to=…, cursor=…, format=…)` | `GET /datasets/traffic_accident/history` | `list[models.TrafficAccident]` |
| `download_index_traffic_accident()` | `GET /downloads/traffic_accident/index.json` | `models.DownloadIndex` |
| `download_traffic_accident(month)` | `GET /downloads/traffic_accident/{month}.csv.gz` | `Any` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `county` | `str` | latest, history |
| `format` | `Literal['json', 'csv']` | latest, history |
| `from_` | `str` | history |
| `to` | `str` | history |
| `cursor` | `str` | history |
| `month` | `str` | download |

## 經濟 economy

### building_permit

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_building_permit()` | `GET /datasets/building_permit` | `models.DescribeBuildingPermitData` |
| `latest_building_permit(format=…)` | `GET /datasets/building_permit/latest` | `list[models.BuildingPermit]` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `format` | `Literal['json', 'csv']` | latest |

### econ_indicator

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_econ_indicator()` | `GET /datasets/econ_indicator` | `models.DescribeEconIndicatorData` |
| `latest_econ_indicator(format=…)` | `GET /datasets/econ_indicator/latest` | `list[models.EconIndicator]` |
| `history_econ_indicator(from_=…, to=…, cursor=…, format=…)` | `GET /datasets/econ_indicator/history` | `list[models.EconIndicator]` |
| `download_index_econ_indicator()` | `GET /downloads/econ_indicator/index.json` | `models.DownloadIndex` |
| `download_econ_indicator(month)` | `GET /downloads/econ_indicator/{month}.csv.gz` | `Any` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `format` | `Literal['json', 'csv']` | latest, history |
| `from_` | `str` | history |
| `to` | `str` | history |
| `cursor` | `str` | history |
| `month` | `str` | download |

### foreign_resident

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_foreign_resident()` | `GET /datasets/foreign_resident` | `models.DescribeForeignResidentData` |
| `latest_foreign_resident(county=…, format=…)` | `GET /datasets/foreign_resident/latest` | `list[models.ForeignResident]` |
| `history_foreign_resident(county=…, from_=…, to=…, cursor=…, format=…)` | `GET /datasets/foreign_resident/history` | `list[models.ForeignResident]` |
| `download_index_foreign_resident()` | `GET /downloads/foreign_resident/index.json` | `models.DownloadIndex` |
| `download_foreign_resident(month)` | `GET /downloads/foreign_resident/{month}.csv.gz` | `Any` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `county` | `str` | latest, history |
| `format` | `Literal['json', 'csv']` | latest, history |
| `from_` | `str` | history |
| `to` | `str` | history |
| `cursor` | `str` | history |
| `month` | `str` | download |

### income_town

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_income_town()` | `GET /datasets/income_town` | `models.DescribeIncomeTownData` |
| `latest_income_town(county=…, format=…)` | `GET /datasets/income_town/latest` | `list[models.IncomeTown]` |
| `history_income_town(county=…, from_=…, to=…, cursor=…, format=…)` | `GET /datasets/income_town/history` | `list[models.IncomeTown]` |
| `download_index_income_town()` | `GET /downloads/income_town/index.json` | `models.DownloadIndex` |
| `download_income_town(month)` | `GET /downloads/income_town/{month}.csv.gz` | `Any` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `county` | `str` | latest, history |
| `format` | `Literal['json', 'csv']` | latest, history |
| `from_` | `str` | history |
| `to` | `str` | history |
| `cursor` | `str` | history |
| `month` | `str` | download |

### industry_stat

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_industry_stat()` | `GET /datasets/industry_stat` | `models.DescribeIndustryStatData` |
| `latest_industry_stat(format=…)` | `GET /datasets/industry_stat/latest` | `list[models.IndustryStat]` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `format` | `Literal['json', 'csv']` | latest |

### market_daily

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_market_daily()` | `GET /datasets/market_daily` | `models.DescribeMarketDailyData` |
| `latest_market_daily(format=…)` | `GET /datasets/market_daily/latest` | `list[models.MarketDaily]` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `format` | `Literal['json', 'csv']` | latest |

### occ_injury

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_occ_injury()` | `GET /datasets/occ_injury` | `models.DescribeOccInjuryData` |
| `latest_occ_injury(county=…, format=…)` | `GET /datasets/occ_injury/latest` | `list[models.OccInjury]` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `county` | `str` | latest |
| `format` | `Literal['json', 'csv']` | latest |

### parental_leave

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_parental_leave()` | `GET /datasets/parental_leave` | `models.DescribeParentalLeaveData` |
| `latest_parental_leave(format=…)` | `GET /datasets/parental_leave/latest` | `list[models.ParentalLeave]` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `format` | `Literal['json', 'csv']` | latest |

### real_estate

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_real_estate()` | `GET /datasets/real_estate` | `models.DescribeRealEstateData` |
| `latest_real_estate(county=…, cursor=…, format=…)` | `GET /datasets/real_estate/latest` | `list[models.RealEstate]` |
| `history_real_estate(county=…, from_=…, to=…, cursor=…, format=…)` | `GET /datasets/real_estate/history` | `list[models.RealEstate]` |
| `download_index_real_estate()` | `GET /downloads/real_estate/index.json` | `models.DownloadIndex` |
| `download_real_estate(month)` | `GET /downloads/real_estate/{month}.csv.gz` | `Any` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `county` | `str` | latest, history |
| `cursor` | `str` | latest, history |
| `format` | `Literal['json', 'csv']` | latest, history |
| `from_` | `str` | history |
| `to` | `str` | history |
| `month` | `str` | download |

### tax_revenue

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_tax_revenue()` | `GET /datasets/tax_revenue` | `models.DescribeTaxRevenueData` |
| `latest_tax_revenue(format=…)` | `GET /datasets/tax_revenue/latest` | `list[models.TaxRevenue]` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `format` | `Literal['json', 'csv']` | latest |

### trade

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_trade()` | `GET /datasets/trade` | `models.DescribeTradeData` |
| `latest_trade(format=…)` | `GET /datasets/trade/latest` | `list[models.Trade]` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `format` | `Literal['json', 'csv']` | latest |

### unemp_county

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_unemp_county()` | `GET /datasets/unemp_county` | `models.DescribeUnempCountyData` |
| `latest_unemp_county(format=…)` | `GET /datasets/unemp_county/latest` | `list[models.UnempCounty]` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `format` | `Literal['json', 'csv']` | latest |

### visitor_arrival

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_visitor_arrival()` | `GET /datasets/visitor_arrival` | `models.DescribeVisitorArrivalData` |
| `latest_visitor_arrival(format=…)` | `GET /datasets/visitor_arrival/latest` | `list[models.VisitorArrival]` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `format` | `Literal['json', 'csv']` | latest |

### wage_month

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_wage_month()` | `GET /datasets/wage_month` | `models.DescribeWageMonthData` |
| `latest_wage_month(format=…)` | `GET /datasets/wage_month/latest` | `list[models.WageMonth]` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `format` | `Literal['json', 'csv']` | latest |

## 農業 agriculture

### crop_output

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_crop_output()` | `GET /datasets/crop_output` | `models.DescribeCropOutputData` |
| `latest_crop_output(format=…)` | `GET /datasets/crop_output/latest` | `list[models.CropOutput]` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `format` | `Literal['json', 'csv']` | latest |

### farm_price

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_farm_price()` | `GET /datasets/farm_price` | `models.DescribeFarmPriceData` |
| `latest_farm_price(format=…)` | `GET /datasets/farm_price/latest` | `list[models.FarmPrice]` |
| `history_farm_price(from_=…, to=…, cursor=…, format=…)` | `GET /datasets/farm_price/history` | `list[models.FarmPrice]` |
| `download_index_farm_price()` | `GET /downloads/farm_price/index.json` | `models.DownloadIndex` |
| `download_farm_price(month)` | `GET /downloads/farm_price/{month}.csv.gz` | `Any` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `format` | `Literal['json', 'csv']` | latest, history |
| `from_` | `str` | history |
| `to` | `str` | history |
| `cursor` | `str` | history |
| `month` | `str` | download |

### fishery

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_fishery()` | `GET /datasets/fishery` | `models.DescribeFisheryData` |
| `latest_fishery(format=…)` | `GET /datasets/fishery/latest` | `list[models.Fishery]` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `format` | `Literal['json', 'csv']` | latest |

### food_rejection

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_food_rejection()` | `GET /datasets/food_rejection` | `models.DescribeFoodRejectionData` |
| `latest_food_rejection(format=…)` | `GET /datasets/food_rejection/latest` | `list[models.FoodRejection]` |
| `history_food_rejection(from_=…, to=…, cursor=…, format=…)` | `GET /datasets/food_rejection/history` | `list[models.FoodRejection]` |
| `download_index_food_rejection()` | `GET /downloads/food_rejection/index.json` | `models.DownloadIndex` |
| `download_food_rejection(month)` | `GET /downloads/food_rejection/{month}.csv.gz` | `Any` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `format` | `Literal['json', 'csv']` | latest, history |
| `from_` | `str` | history |
| `to` | `str` | history |
| `cursor` | `str` | history |
| `month` | `str` | download |

### hog_trade

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_hog_trade()` | `GET /datasets/hog_trade` | `models.DescribeHogTradeData` |
| `latest_hog_trade(format=…)` | `GET /datasets/hog_trade/latest` | `list[models.HogTrade]` |
| `history_hog_trade(from_=…, to=…, cursor=…, format=…)` | `GET /datasets/hog_trade/history` | `list[models.HogTrade]` |
| `download_index_hog_trade()` | `GET /downloads/hog_trade/index.json` | `models.DownloadIndex` |
| `download_hog_trade(month)` | `GET /downloads/hog_trade/{month}.csv.gz` | `Any` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `format` | `Literal['json', 'csv']` | latest, history |
| `from_` | `str` | history |
| `to` | `str` | history |
| `cursor` | `str` | history |
| `month` | `str` | download |

### poultry_price

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_poultry_price()` | `GET /datasets/poultry_price` | `models.DescribePoultryPriceData` |
| `latest_poultry_price(format=…)` | `GET /datasets/poultry_price/latest` | `list[models.PoultryPrice]` |
| `history_poultry_price(from_=…, to=…, cursor=…, format=…)` | `GET /datasets/poultry_price/history` | `list[models.PoultryPrice]` |
| `download_index_poultry_price()` | `GET /downloads/poultry_price/index.json` | `models.DownloadIndex` |
| `download_poultry_price(month)` | `GET /downloads/poultry_price/{month}.csv.gz` | `Any` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `format` | `Literal['json', 'csv']` | latest, history |
| `from_` | `str` | history |
| `to` | `str` | history |
| `cursor` | `str` | history |
| `month` | `str` | download |

### shelter

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_shelter()` | `GET /datasets/shelter` | `models.DescribeShelterData` |
| `latest_shelter(county=…, cursor=…, format=…)` | `GET /datasets/shelter/latest` | `list[models.Shelter]` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `county` | `str` | latest |
| `cursor` | `str` | latest |
| `format` | `Literal['json', 'csv']` | latest |

### shelter_animal

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_shelter_animal()` | `GET /datasets/shelter_animal` | `models.DescribeShelterAnimalData` |
| `latest_shelter_animal(county=…, cursor=…, format=…)` | `GET /datasets/shelter_animal/latest` | `list[models.ShelterAnimal]` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `county` | `str` | latest |
| `cursor` | `str` | latest |
| `format` | `Literal['json', 'csv']` | latest |

### shelter_report

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_shelter_report()` | `GET /datasets/shelter_report` | `models.DescribeShelterReportData` |
| `latest_shelter_report(county=…, format=…)` | `GET /datasets/shelter_report/latest` | `list[models.ShelterReport]` |
| `history_shelter_report(county=…, from_=…, to=…, cursor=…, format=…)` | `GET /datasets/shelter_report/history` | `list[models.ShelterReport]` |
| `download_index_shelter_report()` | `GET /downloads/shelter_report/index.json` | `models.DownloadIndex` |
| `download_shelter_report(month)` | `GET /downloads/shelter_report/{month}.csv.gz` | `Any` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `county` | `str` | latest, history |
| `format` | `Literal['json', 'csv']` | latest, history |
| `from_` | `str` | history |
| `to` | `str` | history |
| `cursor` | `str` | history |
| `month` | `str` | download |

### shelter_stats

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_shelter_stats()` | `GET /datasets/shelter_stats` | `models.DescribeShelterStatsData` |
| `latest_shelter_stats(county=…, format=…)` | `GET /datasets/shelter_stats/latest` | `list[models.ShelterStats]` |
| `history_shelter_stats(county=…, from_=…, to=…, cursor=…, format=…)` | `GET /datasets/shelter_stats/history` | `list[models.ShelterStats]` |
| `download_index_shelter_stats()` | `GET /downloads/shelter_stats/index.json` | `models.DownloadIndex` |
| `download_shelter_stats(month)` | `GET /downloads/shelter_stats/{month}.csv.gz` | `Any` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `county` | `str` | latest, history |
| `format` | `Literal['json', 'csv']` | latest, history |
| `from_` | `str` | history |
| `to` | `str` | history |
| `cursor` | `str` | history |
| `month` | `str` | download |

## 健康 health

### aed

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_aed()` | `GET /datasets/aed` | `models.DescribeAedData` |
| `latest_aed(county=…, format=…)` | `GET /datasets/aed/latest` | `list[models.Aed]` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `county` | `str` | latest |
| `format` | `Literal['json', 'csv']` | latest |

### cancer_incidence

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_cancer_incidence()` | `GET /datasets/cancer_incidence` | `models.DescribeCancerIncidenceData` |
| `latest_cancer_incidence(format=…)` | `GET /datasets/cancer_incidence/latest` | `list[models.CancerIncidence]` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `format` | `Literal['json', 'csv']` | latest |

### death_cause

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_death_cause()` | `GET /datasets/death_cause` | `models.DescribeDeathCauseData` |
| `latest_death_cause(county=…, format=…)` | `GET /datasets/death_cause/latest` | `list[models.DeathCause]` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `county` | `str` | latest |
| `format` | `Literal['json', 'csv']` | latest |

### dengue_daily

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_dengue_daily()` | `GET /datasets/dengue_daily` | `models.DescribeDengueDailyData` |
| `latest_dengue_daily(county=…, format=…)` | `GET /datasets/dengue_daily/latest` | `list[models.DengueDaily]` |
| `history_dengue_daily(county=…, from_=…, to=…, cursor=…, format=…)` | `GET /datasets/dengue_daily/history` | `list[models.DengueDaily]` |
| `download_index_dengue_daily()` | `GET /downloads/dengue_daily/index.json` | `models.DownloadIndex` |
| `download_dengue_daily(month)` | `GET /downloads/dengue_daily/{month}.csv.gz` | `Any` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `county` | `str` | latest, history |
| `format` | `Literal['json', 'csv']` | latest, history |
| `from_` | `str` | history |
| `to` | `str` | history |
| `cursor` | `str` | history |
| `month` | `str` | download |

### drug_claim

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_drug_claim()` | `GET /datasets/drug_claim` | `models.DescribeDrugClaimData` |
| `latest_drug_claim(format=…)` | `GET /datasets/drug_claim/latest` | `list[models.DrugClaim]` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `format` | `Literal['json', 'csv']` | latest |

### er_crowding

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_er_crowding()` | `GET /datasets/er_crowding` | `models.DescribeErCrowdingData` |
| `latest_er_crowding(county=…, format=…)` | `GET /datasets/er_crowding/latest` | `list[models.ErCrowding]` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `county` | `str` | latest |
| `format` | `Literal['json', 'csv']` | latest |

### home_care

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_home_care()` | `GET /datasets/home_care` | `models.DescribeHomeCareData` |
| `latest_home_care(county=…, format=…)` | `GET /datasets/home_care/latest` | `list[models.HomeCare]` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `county` | `str` | latest |
| `format` | `Literal['json', 'csv']` | latest |

### imaging_device

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_imaging_device()` | `GET /datasets/imaging_device` | `models.DescribeImagingDeviceData` |
| `latest_imaging_device(county=…, format=…)` | `GET /datasets/imaging_device/latest` | `list[models.ImagingDevice]` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `county` | `str` | latest |
| `format` | `Literal['json', 'csv']` | latest |

### ltc_facility

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_ltc_facility()` | `GET /datasets/ltc_facility` | `models.DescribeLtcFacilityData` |
| `latest_ltc_facility(county=…, cursor=…, format=…)` | `GET /datasets/ltc_facility/latest` | `list[models.LtcFacility]` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `county` | `str` | latest |
| `cursor` | `str` | latest |
| `format` | `Literal['json', 'csv']` | latest |

### medical_facility

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_medical_facility()` | `GET /datasets/medical_facility` | `models.DescribeMedicalFacilityData` |
| `latest_medical_facility(county=…, cursor=…, format=…)` | `GET /datasets/medical_facility/latest` | `list[models.MedicalFacility]` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `county` | `str` | latest |
| `cursor` | `str` | latest |
| `format` | `Literal['json', 'csv']` | latest |

### nhi_indicator

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_nhi_indicator()` | `GET /datasets/nhi_indicator` | `models.DescribeNhiIndicatorData` |
| `latest_nhi_indicator(county=…, format=…)` | `GET /datasets/nhi_indicator/latest` | `list[models.NhiIndicator]` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `county` | `str` | latest |
| `format` | `Literal['json', 'csv']` | latest |

### nhi_visit

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_nhi_visit()` | `GET /datasets/nhi_visit` | `models.DescribeNhiVisitData` |
| `latest_nhi_visit(county=…, format=…)` | `GET /datasets/nhi_visit/latest` | `list[models.NhiVisit]` |
| `history_nhi_visit(county=…, from_=…, to=…, cursor=…, format=…)` | `GET /datasets/nhi_visit/history` | `list[models.NhiVisit]` |
| `download_index_nhi_visit()` | `GET /downloads/nhi_visit/index.json` | `models.DownloadIndex` |
| `download_nhi_visit(month)` | `GET /downloads/nhi_visit/{month}.csv.gz` | `Any` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `county` | `str` | latest, history |
| `format` | `Literal['json', 'csv']` | latest, history |
| `from_` | `str` | history |
| `to` | `str` | history |
| `cursor` | `str` | history |
| `month` | `str` | download |

### self_pay_item

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_self_pay_item()` | `GET /datasets/self_pay_item` | `models.DescribeSelfPayItemData` |
| `latest_self_pay_item(county=…, format=…)` | `GET /datasets/self_pay_item/latest` | `list[models.SelfPayItem]` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `county` | `str` | latest |
| `format` | `Literal['json', 'csv']` | latest |

## 社會 society

### crime_month

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_crime_month()` | `GET /datasets/crime_month` | `models.DescribeCrimeMonthData` |
| `latest_crime_month(county=…, format=…)` | `GET /datasets/crime_month/latest` | `list[models.CrimeMonth]` |
| `history_crime_month(county=…, from_=…, to=…, cursor=…, format=…)` | `GET /datasets/crime_month/history` | `list[models.CrimeMonth]` |
| `download_index_crime_month()` | `GET /downloads/crime_month/index.json` | `models.DownloadIndex` |
| `download_crime_month(month)` | `GET /downloads/crime_month/{month}.csv.gz` | `Any` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `county` | `str` | latest, history |
| `format` | `Literal['json', 'csv']` | latest, history |
| `from_` | `str` | history |
| `to` | `str` | history |
| `cursor` | `str` | history |
| `month` | `str` | download |

### election

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_election()` | `GET /datasets/election` | `models.DescribeElectionData` |
| `latest_election(format=…)` | `GET /datasets/election/latest` | `list[models.Election]` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `format` | `Literal['json', 'csv']` | latest |

### election_live

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_election_live()` | `GET /datasets/election_live` | `models.DescribeElectionLiveData` |
| `latest_election_live(county=…, format=…)` | `GET /datasets/election_live/latest` | `list[models.ElectionLive]` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `county` | `str` | latest |
| `format` | `Literal['json', 'csv']` | latest |

### low_income

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_low_income()` | `GET /datasets/low_income` | `models.DescribeLowIncomeData` |
| `latest_low_income(format=…)` | `GET /datasets/low_income/latest` | `list[models.LowIncome]` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `format` | `Literal['json', 'csv']` | latest |

### population_year

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_population_year()` | `GET /datasets/population_year` | `models.DescribePopulationYearData` |
| `latest_population_year(county=…, format=…)` | `GET /datasets/population_year/latest` | `list[models.PopulationYear]` |
| `history_population_year(county=…, from_=…, to=…, cursor=…, format=…)` | `GET /datasets/population_year/history` | `list[models.PopulationYear]` |
| `download_index_population_year()` | `GET /downloads/population_year/index.json` | `models.DownloadIndex` |
| `download_population_year(month)` | `GET /downloads/population_year/{month}.csv.gz` | `Any` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `county` | `str` | latest, history |
| `format` | `Literal['json', 'csv']` | latest, history |
| `from_` | `str` | history |
| `to` | `str` | history |
| `cursor` | `str` | history |
| `month` | `str` | download |

### protection_case

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_protection_case()` | `GET /datasets/protection_case` | `models.DescribeProtectionCaseData` |
| `latest_protection_case(county=…, format=…)` | `GET /datasets/protection_case/latest` | `list[models.ProtectionCase]` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `county` | `str` | latest |
| `format` | `Literal['json', 'csv']` | latest |

### referendum

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_referendum()` | `GET /datasets/referendum` | `models.DescribeReferendumData` |
| `latest_referendum(format=…)` | `GET /datasets/referendum/latest` | `list[models.Referendum]` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `format` | `Literal['json', 'csv']` | latest |

### vital_month

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_vital_month()` | `GET /datasets/vital_month` | `models.DescribeVitalMonthData` |
| `latest_vital_month(county=…, format=…)` | `GET /datasets/vital_month/latest` | `list[models.VitalMonth]` |
| `history_vital_month(county=…, from_=…, to=…, cursor=…, format=…)` | `GET /datasets/vital_month/history` | `list[models.VitalMonth]` |
| `download_index_vital_month()` | `GET /downloads/vital_month/index.json` | `models.DownloadIndex` |
| `download_vital_month(month)` | `GET /downloads/vital_month/{month}.csv.gz` | `Any` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `county` | `str` | latest, history |
| `format` | `Literal['json', 'csv']` | latest, history |
| `from_` | `str` | history |
| `to` | `str` | history |
| `cursor` | `str` | history |
| `month` | `str` | download |

### welfare_facility

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_welfare_facility()` | `GET /datasets/welfare_facility` | `models.DescribeWelfareFacilityData` |
| `latest_welfare_facility(county=…, format=…)` | `GET /datasets/welfare_facility/latest` | `list[models.WelfareFacility]` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `county` | `str` | latest |
| `format` | `Literal['json', 'csv']` | latest |

## 設施 facilities

### childcare_center

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_childcare_center()` | `GET /datasets/childcare_center` | `models.DescribeChildcareCenterData` |
| `latest_childcare_center(county=…, cursor=…, format=…)` | `GET /datasets/childcare_center/latest` | `list[models.ChildcareCenter]` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `county` | `str` | latest |
| `cursor` | `str` | latest |
| `format` | `Literal['json', 'csv']` | latest |

### library

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_library()` | `GET /datasets/library` | `models.DescribeLibraryData` |
| `latest_library(county=…, format=…)` | `GET /datasets/library/latest` | `list[models.Library]` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `county` | `str` | latest |
| `format` | `Literal['json', 'csv']` | latest |

### public_toilet

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_public_toilet()` | `GET /datasets/public_toilet` | `models.DescribePublicToiletData` |
| `latest_public_toilet(county=…, format=…)` | `GET /datasets/public_toilet/latest` | `list[models.PublicToilet]` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `county` | `str` | latest |
| `format` | `Literal['json', 'csv']` | latest |

### school

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_school()` | `GET /datasets/school` | `models.DescribeSchoolData` |
| `latest_school(county=…, cursor=…, format=…)` | `GET /datasets/school/latest` | `list[models.School]` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `county` | `str` | latest |
| `cursor` | `str` | latest |
| `format` | `Literal['json', 'csv']` | latest |

### school_students

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_school_students()` | `GET /datasets/school_students` | `models.DescribeSchoolStudentsData` |
| `latest_school_students(county=…, format=…)` | `GET /datasets/school_students/latest` | `list[models.SchoolStudents]` |
| `history_school_students(county=…, from_=…, to=…, cursor=…, format=…)` | `GET /datasets/school_students/history` | `list[models.SchoolStudents]` |
| `download_index_school_students()` | `GET /downloads/school_students/index.json` | `models.DownloadIndex` |
| `download_school_students(month)` | `GET /downloads/school_students/{month}.csv.gz` | `Any` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `county` | `str` | latest, history |
| `format` | `Literal['json', 'csv']` | latest, history |
| `from_` | `str` | history |
| `to` | `str` | history |
| `cursor` | `str` | history |
| `month` | `str` | download |

### sports_venue

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_sports_venue()` | `GET /datasets/sports_venue` | `models.DescribeSportsVenueData` |
| `latest_sports_venue(county=…, format=…)` | `GET /datasets/sports_venue/latest` | `list[models.SportsVenue]` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `county` | `str` | latest |
| `format` | `Literal['json', 'csv']` | latest |

### tourism_attraction

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_tourism_attraction()` | `GET /datasets/tourism_attraction` | `models.DescribeTourismAttractionData` |
| `latest_tourism_attraction(county=…, cursor=…, format=…)` | `GET /datasets/tourism_attraction/latest` | `list[models.TourismAttraction]` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `county` | `str` | latest |
| `cursor` | `str` | latest |
| `format` | `Literal['json', 'csv']` | latest |

### tourism_hotel

| 方法 | HTTP | 回傳 |
|---|---|---|
| `describe_tourism_hotel()` | `GET /datasets/tourism_hotel` | `models.DescribeTourismHotelData` |
| `latest_tourism_hotel(county=…, cursor=…, format=…)` | `GET /datasets/tourism_hotel/latest` | `list[models.TourismHotel]` |

| 參數 | 型別 | 用在 |
|---|---|---|
| `county` | `str` | latest |
| `cursor` | `str` | latest |
| `format` | `Literal['json', 'csv']` | latest |
