import ast
import gzip
import inspect
import json
import re
from datetime import datetime
from functools import lru_cache
from pathlib import Path

import pytest
import test_core
from aiohttp import web

from tw_dashboard import (
    APIError,
    APIResponse,
    Client,
    CSVDocument,
    DataObject,
    Download,
    TextDocument,
    models,
)
from tw_dashboard.model import convert
from tw_dashboard.utils import MISSING


@lru_cache(maxsize=1)
def api_schema():
    return json.loads((Path(__file__).parent / "fixtures" / "api_contract.json").read_text(encoding="utf-8"))


def schema_properties(schema):
    if "$ref" in schema:
        schema = api_schema()["schemas"][schema["$ref"].split("/")[-1]]
    properties = {}
    required = set(schema.get("required", []))
    for part in schema.get("allOf", []):
        inherited, needed = schema_properties(part)
        properties.update(inherited)
        required.update(needed)
    properties.update(schema.get("properties", {}))
    return properties, required


def response_type(schema):
    if "$ref" in schema:
        return models.MODEL_REGISTRY[schema["$ref"].split("/")[-1]]
    if schema.get("type") == "array":
        return list[response_type(schema["items"])]
    return DataObject


def sample(schema, seen=()):
    if "$ref" in schema:
        name = schema["$ref"].split("/")[-1]
        if name in seen:
            raise AssertionError(f"Recursive schema: {name}")
        return sample(api_schema()["schemas"][name], (*seen, name))
    if "enum" in schema:
        return schema["enum"][0]
    for union in ("anyOf", "oneOf"):
        if union in schema:
            return sample(schema[union][0], seen)
    kind = schema.get("type")
    if isinstance(kind, list):
        kind = next((value for value in kind if value != "null"), "null")
    if "allOf" in schema or kind == "object":
        props, _ = schema_properties(schema)
        return {key: sample(value, seen) for key, value in props.items()}
    if kind == "array":
        return [sample(schema.get("items", {}), seen)]
    if schema.get("format") == "date-time":
        return "2026-11-28T12:00:00+08:00"
    if schema.get("format") == "date":
        return "2026-11-28"
    return {"string": "test", "integer": 1, "number": 1.5, "boolean": True, "null": None}.get(kind, {})


def test_every_schema_roundtrip():
    for name, schema in api_schema()["schemas"].items():
        payload = sample(schema)
        model = models.MODEL_REGISTRY[name].from_dict(payload)
        assert isinstance(model, DataObject), name
        assert model.to_dict() == payload, name
        assert models.MODEL_REGISTRY[name].from_dict(model.to_dict()) == model


def test_all_operations_are_explicit_methods():
    import re

    operations = api_schema()["operations"]
    count = 0
    for operation in operations.values():
        name = re.sub(r"(?<!^)(?=[A-Z])", "_", operation["operationId"]).lower()
        assert inspect.iscoroutinefunction(getattr(Client, name)), name
        count += 1
    assert count == len(api_schema()["operations"]) == 428


def test_model_modules_and_annotations():
    import importlib
    from typing import get_type_hints

    from tw_dashboard.models.weather import WeatherObs

    assert WeatherObs is models.WeatherObs
    for name, cls in models.MODEL_REGISTRY.items():
        assert cls.__module__.startswith("tw_dashboard.models."), name
        assert getattr(importlib.import_module(cls.__module__), name) is cls
        get_type_hints(cls)


def test_related_models_share_modules():
    groups = (
        (models.WeatherObs, models.WeatherObsSite, models.TownForecast, models.TownForecastNow, models.TownForecastSite),
        (models.BikeAvailability, models.BikeAvailabilityNow, models.BikeAvailabilitySite, models.TraLive),
        (models.DownloadIndex, models.DownloadIndexFilesItem),
        (models.GetTokenBody, models.Token),
        (models.Error, models.ErrorError, models.OAuthError),
        (models.Source, models.TableMeta, models.HistoryMeta, models.HistoryMeta1),
    )
    for group in groups:
        assert len({cls.__module__ for cls in group}) == 1
    folder = Path(models.__file__).parent
    assert len(list(folder.glob("*.py"))) == 16


def test_data_models_have_no_status_envelopes():
    from tw_dashboard.models import response

    assert all("Response200" not in name for name in models.MODEL_REGISTRY)
    assert "Response200" not in json.dumps(api_schema())
    for name in response.__all__:
        cls = models.MODEL_REGISTRY[name]
        assert cls.__module__ == "tw_dashboard.models.response", name
        assert getattr(response, name) is cls
    folder = Path(models.__file__).parent
    assert list(folder.glob("*response*.py")) == [folder / "response.py"]


def test_all_success_schemas_convert_to_owned_objects():
    for op in api_schema()["operations"].values():
        for status, response in op["responses"].items():
            if not status.startswith("2"):
                continue
            schema = response.get("content", {}).get("application/json", {}).get("schema")
            if schema is not None:
                payload = sample(schema)
                result = convert(payload, response_type(schema))
                assert not isinstance(result, dict)
                if isinstance(result, DataObject):
                    assert result.to_dict() == payload


def test_nested_unknown_fields_and_optional_values():
    payload = {"agency": "test", "extra": {"nested": [{"value": 1}]}}
    source = models.Source.from_dict(payload)
    assert source.extra.nested[0].value == 1
    assert source.license_ is MISSING
    assert source.to_dict() == payload
    assert models.Source(license_="open").to_dict() == {"license": "open"}


def test_signatures_are_single_line():
    root = Path(__file__).resolve().parents[1] / "src"
    for path in root.rglob("*.py"):
        text = path.read_text(encoding="utf-8")
        lines = text.splitlines()
        for node in ast.walk(ast.parse(text)):
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                assert lines[node.lineno - 1].rstrip().endswith(":"), (path, node.name)


def test_model_conversion_uses_python_types():
    payload = {"from": "2026-11-28T12:00:00+08:00", "source": {"license": "open"}, "extra": {"nested": [1]}}
    result = models.HistoryMeta.from_dict(payload)
    assert isinstance(result.from_, datetime)
    assert isinstance(result.source, models.Source)
    assert result.source.license_ == "open"
    assert result["from"] is result.from_
    assert result.source["license"] == "open"
    assert result.extra.nested == [1]
    assert result.to_dict() == payload
    assert result.next_cursor is MISSING
    with pytest.raises(ValueError, match="missing required fields"):
        models.Token.from_dict({"access_token": "token"})


def test_package_has_no_runtime_schema():
    import tw_dashboard.model as model_module

    package = Path(model_module.__file__).parent
    assert not list(package.rglob("*.json"))
    assert not hasattr(model_module, "api_schema")
    assert not hasattr(models.Token, "__schema_name__")


class EndpointTests(test_core.HTTPTests):
    async def asyncSetUp(self):
        await super().asyncSetUp()
        # Serve API and downloads
        self.payloads = {}

    async def handle(self, request):
        path = request.path.removeprefix("/api/v1")
        if path == "/auth/token":
            body = await request.post()
            self.payloads["token"] = (request.method, request.content_type, dict(body))
            assert body["grant_type"] == "client_credentials"
            if body.get("client_secret") == "invalid":
                return web.json_response({"error": "invalid_client"}, status=401)
            return web.json_response({"access_token": "access", "token_type": "Bearer", "expires_in": 86400})
        if path == "/datasets/weather_obs/latest":
            if request.query.get("format") == "csv":
                return web.Response(text="station_id,temp_c\nC0A,25.5\n", content_type="text/csv")
            if request.headers.get("If-None-Match") == "unchanged":
                return web.Response(status=304)
            if request.query.get("county") == "error":
                return web.json_response(sample(api_schema()["schemas"]["Error"]), status=400)
            op = api_schema()["operations"]["latestWeatherObs"]
            schema = op["responses"]["200"]["content"]["application/json"]["schema"]
            return web.json_response(sample(schema), headers={"ETag": "version1"})
        if path.startswith("/components/"):
            return web.Response(text="<iframe></iframe>", content_type="text/html")
        return await super().handle(request)

    async def test_typed_endpoint_and_metadata(self):
        async with Client() as client:
            result = await client.latest_weather_obs(detailed=True)
            assert isinstance(result, APIResponse)
            assert result.status == 200
            assert result.headers["Etag"] == "version1"
            schema = api_schema()["operations"]["latestWeatherObs"]["responses"]["200"]["content"]["application/json"]["schema"]
            payload = sample(schema)
            assert isinstance(result.data, list)
            assert [item.to_dict() for item in result.data] == payload["data"]
            assert isinstance(result.data[0], models.WeatherObs)
            assert result.meta.to_dict() == payload["meta"]
            observations = await client.latest_weather_obs()
            assert isinstance(observations, list)
            assert isinstance(observations[0], models.WeatherObs)
            unchanged = await client.latest_weather_obs(if_none_match="unchanged", detailed=True)
            assert unchanged.status == 304 and unchanged.data is None

    async def test_responses_are_cached_until_expired_or_forced(self):
        from unittest.mock import patch

        hits = []

        def count(client):
            original = client._requester._request

            async def counting(*args, **kwargs):
                hits.append(args)
                return await original(*args, **kwargs)

            client._requester._request = counting

        async with Client() as client:
            count(client)
            with patch("tw_dashboard.cache.time.monotonic", return_value=0.0) as clock:
                first = await client.latest_weather_obs(detailed=True)
                again = await client.latest_weather_obs()
                assert len(hits) == 1
                assert again is first.data
                assert (await client.latest_weather_obs(detailed=True)) is first
                await client.latest_weather_obs(format="csv")
                assert len(hits) == 2
                forced = await client.latest_weather_obs(force=True, detailed=True)
                assert len(hits) == 3 and forced is not first
                assert (await client.latest_weather_obs(detailed=True)) is forced
                clock.return_value = 599.0
                await client.latest_weather_obs()
                assert len(hits) == 3
                clock.return_value = 600.0
                await client.latest_weather_obs()
                assert len(hits) == 4
                for _ in range(2):
                    with self.assertRaises(APIError):
                        await client.latest_weather_obs(county="error")
                assert len(hits) == 6
                for _ in range(2):
                    await client.latest_weather_obs(if_none_match="unchanged")
                assert len(hits) == 8
                client.clear_cache()
                await client.latest_weather_obs()
                assert len(hits) == 9
        async with Client(cache_ttl=None) as client:
            count(client)
            await client.latest_weather_obs()
            await client.latest_weather_obs()
            assert len(hits) == 11

    async def test_token_html_and_errors(self):
        async with Client() as client:
            token = await client.get_token(body={"grant_type": "client_credentials", "client_id": "id", "client_secret": "secret"})
            assert isinstance(token, models.Token)
            assert token.access_token == "access"
            document = await client.get_embed_code(slug="test")
            assert isinstance(document, TextDocument)
            assert document.content == "<iframe></iframe>"
            try:
                await client.latest_weather_obs(county="error")
            except APIError as error:
                assert error.status == 400
                assert isinstance(error.data, models.Error)
            else:
                raise AssertionError("Expected APIError")

    async def test_authenticate_applies_form_token_and_preserves_it_on_failure(self):
        async with Client() as client:
            client._requester.set_token("old")
            token = await client._authenticate("id +&", "secret +&")
            assert isinstance(token, models.Token)
            assert self.payloads["token"] == ("POST", "application/x-www-form-urlencoded", {"grant_type": "client_credentials", "client_id": "id +&", "client_secret": "secret +&"})
            assert (await client._get("echo")).auth == "Bearer access"
            with self.assertRaises(APIError):
                await client._authenticate("id", "invalid")
            assert (await client._get("echo")).auth == "Bearer access"
        async with client:
            assert (await client._get("echo")).auth == "Bearer access"
            client._requester.set_token(None)
            assert (await client._get("echo")).auth is None

    async def test_authenticate_timeout(self):
        from unittest.mock import AsyncMock, patch

        async with Client() as client:
            token = models.Token(access_token="access", token_type="Bearer", expires_in=86400)
            with patch.object(client, "get_token", new_callable=AsyncMock, return_value=token) as get_token:
                await client._authenticate("id", "secret")
                assert get_token.call_args.kwargs["timeout"].total == 30
                await client._authenticate("id", "secret", timeout=5)
                assert get_token.call_args.kwargs["timeout"].total == 5
                with self.assertRaises(ValueError):
                    await client._authenticate("id", "secret", timeout=0)

    async def test_refresh_uses_cached_credentials_and_replaces_token(self):
        from unittest.mock import AsyncMock, patch

        async with Client(client_id="cached id", client_secret="cached secret") as client:
            first = client._cache.get("auth.token")
            assert client._cache.get("auth.token") is first
            credentials = client._cache.get("auth.credentials")
            assert credentials.client_id == "cached id"
            assert credentials.client_secret == "cached secret"
            refreshed = models.Token(access_token="refreshed", token_type="Bearer", expires_in=86400)
            with patch.object(client, "get_token", new_callable=AsyncMock, return_value=refreshed) as get_token:
                assert await client.refresh_token(timeout=7) is refreshed
                assert get_token.call_args.kwargs["body"].to_dict() == credentials.to_dict()
                assert get_token.call_args.kwargs["timeout"].total == 7
            assert client._cache.get("auth.token") is refreshed
            assert (await client._get("echo")).auth == "Bearer refreshed"
            await client.refresh_token()
            assert self.payloads["token"][2]["client_id"] == "cached id"
            assert self.payloads["token"][2]["client_secret"] == "cached secret"

    async def test_refresh_requires_credentials_and_cache_is_isolated(self):
        async with Client() as client:
            with self.assertRaises(RuntimeError):
                await client.refresh_token()
            await client._authenticate("id", "secret")
            other = Client()
            other._requester.set_token("manual")
            with self.assertRaises(RuntimeError):
                await other.refresh_token()
            assert other._cache.get("auth.token") is None
            client._cache.clear()
            with self.assertRaises(RuntimeError):
                await client.refresh_token()

    async def test_failed_refresh_preserves_cached_auth(self):
        from unittest.mock import AsyncMock, patch

        async with Client(client_id="id", client_secret="secret") as client:
            token = client._cache.get("auth.token")
            credentials = client._cache.get("auth.credentials")
            with patch.object(client, "get_token", new_callable=AsyncMock, side_effect=TimeoutError):
                with self.assertRaises(TimeoutError):
                    await client.refresh_token()
            with self.assertRaises(APIError):
                await client._authenticate("other", "invalid")
            assert client._cache.get("auth.token") is token
            assert client._cache.get("auth.credentials") is credentials
            assert (await client._get("echo")).auth == "Bearer access"

    async def test_constructor_credentials_start_and_restart(self):
        from unittest.mock import AsyncMock, patch

        client = Client(client_id="id +&", client_secret="secret +&")
        self.addAsyncCleanup(client.close)
        assert client.closed
        with patch.object(client, "get_token", wraps=client.get_token) as get_token:
            assert await client.start() is client
            assert (await client._get("echo")).auth == "Bearer access"
            assert self.payloads["token"][2]["client_id"] == "id +&"
            session = client._requester._session
            await client.start()
            await client.__aenter__()
            assert client._requester._session is session
            assert get_token.call_count == 1
            await client.close()
            assert client._cache.get("auth.token") is None
            await client.start()
            assert get_token.call_count == 2
            assert client._requester._session is not session

        await client.close()
        with patch.object(client, "get_token", new_callable=AsyncMock, side_effect=TimeoutError):
            with self.assertRaises(TimeoutError):
                await client.start()
        assert client.closed
        assert len(client._cache) == 0
        async with client:
            assert (await client._get("echo")).auth == "Bearer access"

    async def test_constructor_auth_failure_closes_session(self):
        client = Client(client_id="id", client_secret="invalid")
        with self.assertRaises(APIError):
            async with client:
                self.fail("Authentication should fail before entering the context")
        assert client.closed
        assert len(client._cache) == 0

    async def test_csv_rows_are_objects(self):
        async with Client() as client:
            result = await client.latest_weather_obs(format="csv")
            assert isinstance(result, CSVDocument)
            assert isinstance(result.rows[0], DataObject)
            assert result.rows[0].station_id == "C0A"
            assert result.rows[0].temp_c == "25.5"
            assert result.rows[0].to_dict() == {"station_id": "C0A", "temp_c": "25.5"}


class FullCoverageTests(test_core.unittest.IsolatedAsyncioTestCase):
    async def test_every_operation_builds_request_and_parses_response(self):
        import re
        from unittest.mock import AsyncMock, Mock

        from tw_dashboard.model import attribute_name

        async with Client() as client:
            client._requester.set_token("secret")
            client._requester._api = "https://example.test/api/v1"
            for name, op in api_schema()["operations"].items():
                with self.subTest(operation=name):
                    status = next(status for status in op["responses"] if status.startswith("2"))
                    content = op["responses"][status].get("content", {})
                    media = next(iter(content), "application/json")
                    schema = content.get(media, {}).get("schema", {})
                    payload = sample(schema) if media == "application/json" else "test"
                    response = Mock()
                    response.status = int(status)
                    response.content_type = media
                    response.headers = {"Content-Type": media}
                    response.content_disposition = None
                    response.read = AsyncMock(return_value=json.dumps(payload).encode() if media == "application/json" else b"test")
                    response.json = AsyncMock(return_value=payload)
                    response.text = AsyncMock(return_value="test")
                    client._requester._request = AsyncMock(return_value=response)
                    arguments = {attribute_name(p["name"]): sample(p["schema"]) for p in op.get("parameters", [])}
                    if "requestBody" in op:
                        arguments["body"] = sample(next(iter(op["requestBody"]["content"].values()))["schema"])
                    method = re.sub(r"(?<!^)(?=[A-Z])", "_", name).lower()
                    result = await getattr(client, method)(**arguments, detailed=True)
                    assert isinstance(result, APIResponse)
                    assert not isinstance(result.data, dict)
                    if media == "application/json" and "data" in schema.get("properties", {}) and "meta" in schema["properties"]:
                        from tw_dashboard.model import serialize

                        assert serialize(result.data) == payload["data"]
                        assert serialize(result.meta) == payload["meta"]
                    args, kwargs = client._requester._request.call_args
                    assert args[0] == op["method"]
                    assert "{" not in args[1]
                    if op.get("servers", [{}])[0].get("url") == "/":
                        assert kwargs["_base_url"] == "https://example.test"
                    response.close.assert_called_once_with()

    async def test_downloads_preserve_bytes_and_origin_path(self):
        async def handle(request):
            assert request.headers["Authorization"] == "Bearer secret"
            if request.path.endswith("index.json"):
                return web.json_response(sample(api_schema()["schemas"]["DownloadIndex"]))
            assert request.path == "/downloads/aqi_forecast/2026-10.csv.gz"
            return web.Response(body=gzip.compress(b"a,b\n1,2\n"), headers={"Content-Type": "application/gzip", "Content-Encoding": "gzip", "Content-Disposition": 'attachment; filename="data.csv.gz"'})

        app = web.Application()
        app.router.add_get("/downloads/{path:.*}", handle)
        runner = web.AppRunner(app)
        await runner.setup()
        site = web.TCPSite(runner, "127.0.0.1", 0)
        await site.start()
        port = site._server.sockets[0].getsockname()[1]
        try:
            async with Client() as client:
                client._requester.set_token("secret")
                client._requester._api = f"http://127.0.0.1:{port}/api/v1"
                index = await client.download_index_aqi_forecast()
                assert isinstance(index, models.DownloadIndex)
                op = next(op for op in api_schema()["operations"].values() if op["path"].startswith("/downloads/aqi_forecast/") and not op["path"].endswith("index.json"))
                arguments = {p["name"]: "2026-10" for p in op.get("parameters", [])}
                method = re.sub(r"(?<!^)(?=[A-Z])", "_", op["operationId"]).lower()
                result = await getattr(client, method)(**arguments)
                assert isinstance(result, Download)
                assert gzip.decompress(result.content) == b"a,b\n1,2\n"
                assert result.filename == "data.csv.gz"
        finally:
            await runner.cleanup()