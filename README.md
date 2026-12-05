# tw-dashboard

[![PyPI](https://img.shields.io/pypi/v/tw-dashboard.svg)](https://pypi.org/project/tw-dashboard/)
[![downloads](https://img.shields.io/pypi/dm/tw-dashboard.svg)](https://pypi.org/project/tw-dashboard/)
[![Python](https://img.shields.io/pypi/pyversions/tw-dashboard.svg)](https://pypi.org/project/tw-dashboard/)
[![License](https://img.shields.io/github/license/dashboard-tw/tw-dashboard.svg)](https://github.com/dashboard-tw/tw-dashboard/blob/main/LICENSE)

[dashboard.tw](https://dashboard.tw) API 的非同步 Python 套件，以 `aiohttp` 實作，完整型別標註，涵蓋 OpenAPI 文件中 110 個資料集、400+ 個 API 操作。

有部分如 models 由 AI 協助編寫加快開發進度。

## 安裝

```bash
pip install tw-dashboard
```

需要 Python 3.10 以上。

## 快速開始

```python
import asyncio
import os

from tw_dashboard import Client


async def main() -> None:
    async with Client(client_id=os.environ["CLIENT_ID"], client_secret=os.environ["CLIENT_SECRET"]) as client:
        stations = await client.latest_aqi_obs(county="臺北市")
        for station in stations:
            print(station.site_id, station.aqi, station.status)


asyncio.run(main())
```

不想用 `async with` 的話，也可以自己開關連線：

```python
client = Client(client_id=os.environ["CLIENT_ID"], client_secret=os.environ["CLIENT_SECRET"])
await client.start()
try:
    weather = await client.latest_weather_obs()
finally:
    await client.stop()
```

在建構時傳入 client credentials，進入 `async with` 或呼叫 `start()` 時會自動換取 token：

```python
async with Client(client_id=client_id, client_secret=client_secret) as client:
    aeds = await client.latest_aed()
```

用 refresh token 方法：

```python
async with Client(client_id=client_id, client_secret=client_secret) as client:
    await client.refresh_token()
    aeds = await client.latest_aed()
```

## 方法命名

每個資料集都有一組固定命名的方法，把 `<資料集>` 換成資料集代號即可（例如 `aqi_obs`、`weather_obs`、`power_gen`）：

| 方法 | 用途 |
|---|---|
| `describe_<資料集>()` | 資料集說明 |
| `latest_<資料集>()` | 最新資料 |
| `history_<資料集>(from_=…, to=…, cursor=…)` | 歷史資料（分頁） |
| `sites_<資料集>()` | 測站／地點清單 |
| `download_<資料集>(month="YYYY-MM")` | 整月原始檔 |

每個方法都可以加 `detailed=True` 取得狀態碼、標頭與 `meta`。

## 文件

- [使用說明](https://github.com/dashboard-tw/tw-dashboard/blob/main/docs/guide.md)：連線、驗證、回傳資料、分頁、CSV、下載、錯誤處理
- [API 方法參考](https://github.com/dashboard-tw/tw-dashboard/blob/main/docs/api-reference.md)：所有方法、參數與回傳型別（依資料集分類）
- [縣市列舉 County](https://github.com/dashboard-tw/tw-dashboard/blob/main/docs/guide.md#縣市列舉)：22 縣市對照與查詢範例
- [範例程式](https://github.com/dashboard-tw/tw-dashboard/tree/main/examples)

## 開發

```bash
python -m pip install -e ".[dev]"
ruff check .
pytest
```

修改 `src/tw_dashboard/api.py` 後，請重新產生 API 方法參考（測試會檢查它是否為最新）：

```bash
python scripts/gen_api_docs.py
```

測試說明請見 [tests/測試說明.md](https://github.com/dashboard-tw/tw-dashboard/blob/main/tests/測試說明.md)。

## 授權

本套件使用 [MIT License](https://github.com/dashboard-tw/tw-dashboard/blob/main/LICENSE)。API 回傳資料仍依各資料來源的授權條款使用；本套件授權不取代來源資料的授權。
