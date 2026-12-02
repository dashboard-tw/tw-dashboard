import asyncio
import os

from dotenv import load_dotenv

from tw_dashboard import Client, County

CLIENT_ID = ""
CLIENT_SECRET = ""

def load_env() -> None:
    load_dotenv()
    global CLIENT_ID
    global CLIENT_SECRET
    CLIENT_ID = os.getenv("CLIENT_ID")
    CLIENT_SECRET = os.getenv("CLIENT_SECRET")
    if not CLIENT_ID or not CLIENT_SECRET:
        raise RuntimeError("無法載入 CLIENT_ID 或 CLIENT_SECRET")

async def main() -> None:
    load_env()
    client = Client(client_id=CLIENT_ID, client_secret=CLIENT_SECRET)
    async with client:
        # 帶入 County 取得資料
        await client.latest_aed(county=County.TAIPEI_CITY)
        # 更多操作

if __name__ == "__main__":
    asyncio.run(main())