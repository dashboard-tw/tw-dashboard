# 使用說明

這份說明 `tw-dashboard` 的基本用法。所有 API 方法的完整清單請看 [API 方法參考](api-reference.md)。

- [安裝](#安裝)
- [開啟與關閉連線](#開啟與關閉連線)
- [驗證](#驗證)
- [呼叫 API](#呼叫-api)
- [縣市列舉](#縣市列舉)
- [回傳的資料](#回傳的資料)
- [歷史資料與分頁](#歷史資料與分頁)
- [CSV 與月份下載檔](#csv-與月份下載檔)
- [錯誤處理](#錯誤處理)

## 安裝

```bash
pip install tw-dashboard
```

需要 Python 3.10 以上。唯一的相依套件是 `aiohttp`。

## 開啟與關閉連線

`Client` 是非同步的，用之前要先開啟連線，用完要關閉。有兩種寫法，效果一樣。

**寫法一：`async with`（建議）** —— 離開區塊時會自動關閉，就算中間出錯也一樣。

```python
import asyncio
import os

from tw_dashboard import Client


async def main() -> None:
    async with Client(client_id=os.environ["CLIENT_ID"], client_secret=os.environ["CLIENT_SECRET"]) as client:
        stations = await client.latest_aqi_obs(county="臺北市")
        print(len(stations))


asyncio.run(main())
```

**寫法二：`start()` / `stop()`** —— 適合連線要跟著整個程式活著的情況，例如 Discord bot 在 `setup_hook` 開、在關機時關。

```python
import os

from tw_dashboard import Client

client = Client(client_id=os.environ["CLIENT_ID"], client_secret=os.environ["CLIENT_SECRET"])
await client.start()
try:
    stations = await client.latest_aqi_obs(county="臺北市")
finally:
    await client.stop()
```

- `start()` 回傳 client 本身，所以也可以寫 `client = await Client(client_id, client_secret).start()`。
- 已經開啟又再呼叫 `start()` 會沿用現有連線，不會建立新的 session。
- `stop()` 等同 `close()`，重複呼叫不會出錯；關閉後可以再 `start()`。
- `client.closed` 可以查目前是否已關閉。
- 沒開啟就呼叫 API 會丟出 `SessionClosed`。

`Client` 的建構參數：

| 參數 | 預設值 | 說明 |
|---|---|---|
| `timeout` | `300` | 每個請求的逾時秒數 |
| `client_id` | `None` | Client ID，須與 `client_secret` 一起提供 |
| `client_secret` | `None` | Client secret，須與 `client_id` 一起提供 |

帳密必須成對提供。建構物件時不會發送請求；`start()` 或 `async with` 會自動驗證，失敗時關閉連線並拋出例外。

## 驗證

使用 client credentials 換取 token：

```python
import os

from tw_dashboard import Client

async with Client(
    client_id=os.environ["CLIENT_ID"],
    client_secret=os.environ["CLIENT_SECRET"],
) as client:
    stations = await client.latest_aqi_obs(county="臺北市")
    # token 過期時，用剛才的帳密重新換一次
    await client.refresh_token()
```

不需要手動呼叫驗證方法。啟動成功後，token 會自動套用到之後的請求，並快取驗證資料供 `refresh_token()` 使用。初次驗證的逾時為 30 秒；`refresh_token(timeout=30)` 可調整更新 token 的逾時。尚未成功驗證就呼叫 `refresh_token()`，會丟出 `RuntimeError`。

關閉 client 時會清除驗證快取，但保留建構時傳入的帳密；重新開啟時會自動重新驗證。重複啟動已開啟的 client 則沿用現有連線與 token，不會重複驗證。

不要把 `client_id`、`client_secret` 或 token 寫死在程式碼裡，建議放在環境變數或 `.env`（參考 [examples/](../examples/)）。

## 呼叫 API

每個資料集都有一組固定命名的方法，例如空氣品質觀測 `aqi_obs`：

```python
info = await client.describe_aqi_obs()                         # 資料集說明
now = await client.latest_aqi_obs(county="臺北市")               # 最新資料
sites = await client.sites_aqi_obs()                           # 測站清單
past = await client.history_aqi_obs(county="臺北市", from_="2026-11-01", to="2026-11-02")
```

- 所有參數都要用關鍵字傳入。
- 查詢參數 `from` 是 Python 保留字，所以寫成 `from_`。
- 縣市參數可以用代碼（`63000`）、中文（`臺北市`）或英文（`Taipei`）。
- 不知道有哪些資料集時，可以呼叫 `await client.list_datasets()`。

## 縣市列舉

`County` 提供臺灣 22 縣市的列舉，可直接傳給支援 `county` 的 API 方法，避免手動輸入縣市名稱。傳給 API 時會自動轉成內政部五碼縣市代碼（例如 `County.TAIPEI_CITY` 會送出 `63000`）。相容 Python 3.10 以上，不需安裝額外套件。

```python
import asyncio
import os

from tw_dashboard import Client, County


async def main() -> None:
    async with Client(client_id=os.environ["CLIENT_ID"], client_secret=os.environ["CLIENT_SECRET"]) as client:
        stations = await client.latest_aqi_obs(county=County.TAIPEI_CITY)
        print(len(stations))


asyncio.run(main())
```

也可以從 `tw_dashboard.enums` 匯入 `County`。每個成員都是字串型別，值為繁體中文縣市名稱：

```python
County.TAIPEI_CITY.value       # "臺北市"
str(County.TAIPEI_CITY)        # "臺北市"
County.TAIPEI_CITY.code        # "63000"（送給 API 的值）
County("臺北市")               # County.TAIPEI_CITY
list(County)                  # 全部 22 縣市
```

| 成員 | 值 |
|---|---|
| `County.TAIPEI_CITY` | 臺北市 |
| `County.NEW_TAIPEI_CITY` | 新北市 |
| `County.TAOYUAN_CITY` | 桃園市 |
| `County.TAICHUNG_CITY` | 臺中市 |
| `County.TAINAN_CITY` | 臺南市 |
| `County.KAOHSIUNG_CITY` | 高雄市 |
| `County.KEELUNG_CITY` | 基隆市 |
| `County.HSINCHU_CITY` | 新竹市 |
| `County.CHIAYI_CITY` | 嘉義市 |
| `County.YILAN_COUNTY` | 宜蘭縣 |
| `County.HSINCHU_COUNTY` | 新竹縣 |
| `County.MIAOLI_COUNTY` | 苗栗縣 |
| `County.CHANGHUA_COUNTY` | 彰化縣 |
| `County.NANTOU_COUNTY` | 南投縣 |
| `County.YUNLIN_COUNTY` | 雲林縣 |
| `County.CHIAYI_COUNTY` | 嘉義縣 |
| `County.PINGTUNG_COUNTY` | 屏東縣 |
| `County.TAITUNG_COUNTY` | 臺東縣 |
| `County.HUALIEN_COUNTY` | 花蓮縣 |
| `County.PENGHU_COUNTY` | 澎湖縣 |
| `County.KINMEN_COUNTY` | 金門縣 |
| `County.LIENCHIANG_COUNTY` | 連江縣 |

`County` 不會將代碼或英文名稱轉成成員；`County("63000")` 或 `County("Taipei")` 會拋出 `ValueError`。若要使用代碼或英文名稱，仍可將原始字串直接傳給 API 的 `county` 參數。

此列舉只代表縣市，不適用於模型中的國家欄位 `country`；回傳的 `county_code` 也仍是原始字串，不會自動轉成 `County`。

## 回傳的資料

預設只回傳資料本體，型別是 `tw_dashboard.models` 裡的資料類別（例如 `list[models.AqiObs]`），可以用屬性或 `[]` 取值：

```python
for row in now:
    print(row.site_id, row.aqi, row.status)
    print(row["aqi"])          # 同上
    print(row.to_dict())       # 轉成 dict
```

API 之後新增、但套件還沒定義的欄位，會放在 `row.additional_properties`，也一樣可以用屬性取值。

需要 HTTP 狀態碼、標頭或 `meta` 時，加上 `detailed=True`，會回傳 `APIResponse`：

```python
response = await client.latest_aqi_obs(detailed=True)
response.status    # 200
response.headers   # dict
response.data      # 跟不加 detailed 時一樣的資料
response.meta      # 例如 models.TableMeta：dataset、source、last_observed_at …
response.content   # 原始 bytes
```

### 回應快取

`Client` 會把成功的 GET 回應快取 **10 分鐘**。這段期間內用相同參數呼叫同一個方法，會直接回傳快取，不會再送出請求：

```python
first = await client.latest_aqi_obs(county="臺北市")   # 向伺服器抓取
again = await client.latest_aqi_obs(county="臺北市")   # 10 分鐘內：直接用快取
fresh = await client.latest_aqi_obs(county="臺北市", force=True)  # 強制重新抓取，並更新快取
```

- 參數不同（例如 `county`、`format`、`if_none_match`）會分開快取。
- 只快取 2xx 回應；錯誤回應與 `304` 都不會被快取。
- 快取命中時回傳的是同一個物件，修改它會影響之後拿到的快取資料。
- 用 `Client(cache_ttl=秒數)` 調整時間，`Client(cache_ttl=None)` 停用快取；`client.clear_cache()` 清空所有回應快取，`close()` 時也會清空。

### 快取（ETag）

資料集方法都接受 `if_none_match`。把上次回應的 `ETag` 帶回去，資料沒變時伺服器會回 `304`，此時 `data` 是 `None`：

```python
first = await client.latest_aqi_obs(detailed=True)
etag = first.headers.get("ETag")
again = await client.latest_aqi_obs(if_none_match=etag, detailed=True)
if again.status == 304:
    print("資料沒有更新")
```

### 傳給 aiohttp 的額外參數

方法最後的 `**request_options` 會原封不動交給 `aiohttp`，例如單一請求改用較短的逾時：

```python
import aiohttp

await client.latest_aqi_obs(timeout=aiohttp.ClientTimeout(total=10))
```

## 歷史資料與分頁

`history_*` 方法一次只回傳一頁，下一頁的位置在 `meta.next_cursor`：

```python
rows = []
cursor = None
while True:
    kwargs = {"cursor": cursor} if cursor else {}
    page = await client.history_aqi_obs(county="臺北市", from_="2026-11-01", to="2026-11-30", detailed=True, **kwargs)
    rows.extend(page.data)
    cursor = getattr(page.meta, "next_cursor", None)
    if not isinstance(cursor, str):
        break
```

## CSV 與月份下載檔

大部分 `latest_*` / `history_*` 方法都有 `format` 參數。設成 `"csv"` 時回傳 `CSVDocument`：

```python
doc = await client.latest_aqi_obs(format="csv")
doc.content   # 原始 CSV 文字
doc.rows      # 每一列轉成的 DataObject
```

部分資料集提供整個月份的原始檔：

```python
index = await client.download_index_aqi_obs()          # 可下載的月份
file = await client.download_aqi_obs(month="2026-10")  # 回傳 Download

file.filename      # 伺服器提供的檔名（可能是 None）
file.media_type
with open(file.filename or "data.csv.gz", "wb") as f:
    f.write(file.content)   # 保持 gzip 壓縮，不會自動解壓
```

## 錯誤處理

SDK 自訂例外繼承自 `TWDashboardException`；參數驗證也可能丟出 Python 內建的 `ValueError` 或 `RuntimeError`：

| 例外 | 什麼時候發生 |
|---|---|
| `APIError` | API 回傳 4xx / 5xx。`e.status` 是狀態碼，`e.data` 是錯誤內容（`models.Error`，驗證端點則是 `models.OAuthError`），`e.response` 是完整的 `APIResponse` |
| `SessionClosed` | 還沒 `start()`（或不在 `async with` 裡）就呼叫 API |
| `SessionExists` | 直接使用底層 `Requester`，在連線已開啟時再次呼叫 `init()`；重複呼叫 `Client.start()` 不會丟出此例外 |
| `ValueError` | 缺少必填參數，或參數不合法 |
| `RuntimeError` | 尚未以帳密成功啟動 client，或關閉後清除了驗證快取，就呼叫 `refresh_token()` |

網路層的錯誤（逾時、連不上）會直接丟出 `aiohttp` / `asyncio` 的例外。

```python
from tw_dashboard import APIError

try:
    await client.latest_aqi_obs(county="臺北市")
except APIError as e:
    print(e.status, e.data)
```
