# tw-dashboard

以 aiohttp 實作的非同步 dashboard.tw API 套件，支援專案 OpenAPI 文件中的 400+ 操作。

有部分如models由AI協助編寫加快開發進度。

## 本地安裝(開發)

```bash
python -m pip install -e .
```

## 快速範例

```python
import asyncio
import os

from tw_dashboard import Client, models


async def main():
    async with Client(token=os.environ["DASHBOARD_TOKEN"]) as client:
        result = await client.latest_weather_obs()
        for observation in result:
            assert isinstance(observation, models.WeatherObs)
            print(observation.station_id, observation.temp_c)
        print([observation.to_dict() for observation in result])

        response = await client.latest_weather_obs(detailed=True)
        print(response.status, response.headers, response.data, response.meta)


asyncio.run(main())
```

## 套件範例

目前尚未開發完成，請耐心等待。

## 單元測試

請見單元測試 [測試說明](/tests/測試說明.md) 。

## 授權

本套件使用 [GPL-3.0-only](/LICENSE)。API 回傳資料仍依各資料來源的授權條款使用；本套件授權不取代來源資料的授權。