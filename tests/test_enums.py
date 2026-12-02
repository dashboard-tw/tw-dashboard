import json
from unittest.mock import AsyncMock, Mock

import pytest

from tw_dashboard import Client, County
from tw_dashboard.model import serialize


def test_county_names():
    expected = {
        "臺北市", "新北市", "桃園市", "臺中市", "臺南市", "高雄市",
        "基隆市", "新竹市", "嘉義市", "宜蘭縣", "新竹縣", "苗栗縣",
        "彰化縣", "南投縣", "雲林縣", "嘉義縣", "屏東縣", "臺東縣",
        "花蓮縣", "澎湖縣", "金門縣", "連江縣",
    }
    assert len(County) == len(County.__members__) == 22
    assert {county.value for county in County} == expected
    for county in County:
        assert isinstance(county, str)
        assert str(county) == county.value
        assert County(county.value) is county
        assert county.code.isdigit() and len(county.code) == 5
        assert json.loads(json.dumps(serialize({"county": county}))) == {"county": county.value}
    assert County.HSINCHU_CITY != County.HSINCHU_COUNTY
    assert County.CHIAYI_CITY != County.CHIAYI_COUNTY
    with pytest.raises(ValueError):
        County("不存在的縣市")


def test_county_endpoint_parameter():
    import asyncio

    async def run():
        response = Mock()
        response.status = 204
        response.content_type = "application/json"
        response.headers = {}
        response.read = AsyncMock(return_value=b"")
        async with Client() as client:
            client._requester._request = AsyncMock(return_value=response)
            await client.latest_aed(county=County.TAIPEI_CITY)
            assert client._requester._request.call_args.kwargs["params"] == {"county": "63000"}
            response.close.assert_called_once_with()

    asyncio.run(run())