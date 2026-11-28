import csv
import io
from types import TracebackType
from typing import Any
from urllib.parse import quote, urlsplit, urlunsplit

import aiohttp

from .api import APIMethods
from .cache import CacheManager
from .model import (
    APIResponse,
    CSVDocument,
    Download,
    TextDocument,
    api_schema,
    convert,
    serialize,
)
from .models.auth import GetTokenBody, Token
from .requester import Requester
from .utils import MISSING


class Client(APIMethods):
    """Async API client"""

    def __init__(self, timeout: int | float = 300, *, base_url: str = "https://dashboard.tw/api/v1", token: str | None = None) -> None:
        self.requester = Requester(timeout, base_url=base_url, token=token)
        self.cache = CacheManager()

    @property
    def closed(self) -> bool:
        return self.requester.closed

    def init(self) -> None:
        self.requester.init()

    async def close(self) -> None:
        await self.requester.close()

    async def authenticate(self, client_id: str, client_secret: str, *, timeout: int | float = 30) -> Token:
        """Authenticate and cache credentials"""
        if timeout <= 0:
            raise ValueError("timeout must be greater than zero.")
        token = await self.get_token(body=GetTokenBody(grant_type="client_credentials", client_id=client_id, client_secret=client_secret), timeout=aiohttp.ClientTimeout(total=timeout))
        if not isinstance(token, Token) or token.token_type != "Bearer" or not token.access_token:
            raise ValueError("Expected a non-empty Bearer token response.")
        self.requester.set_token(token.access_token)
        self.cache.set("auth.credentials", GetTokenBody(grant_type="client_credentials", client_id=client_id, client_secret=client_secret), force=True)
        self.cache.set("auth.token", token, force=True)
        return token

    async def refresh_token(self, *, timeout: int | float = 30) -> Token:
        """Refresh the cached token"""
        credentials = self.cache.get("auth.credentials")
        if not isinstance(credentials, GetTokenBody):
            raise RuntimeError("Call authenticate(client_id, client_secret) before refreshing the token.")
        if not isinstance(credentials.client_id, str) or not isinstance(credentials.client_secret, str):
            raise ValueError("Cached credentials must contain a client ID and secret.")
        return await self.authenticate(credentials.client_id, credentials.client_secret, timeout=timeout)

    async def __aenter__(self) -> "Client":
        self.init()
        return self

    async def __aexit__(self, exc_type: type[BaseException] | None, exc_value: BaseException | None, traceback: TracebackType | None) -> None:
        await self.close()

    async def request(self, method: str, path: str = "", **kwargs: Any) -> Any:
        """Send a request"""
        _, data = await self.requester.request(method, path, **kwargs)
        return convert(data)

    async def _call_operation(self, operation_id: str, arguments: dict[str, Any], *, body: Any = MISSING, detailed: bool = False, **request_options: Any) -> Any:
        operation = api_schema()["operations"][operation_id]
        path = operation["path"]
        params = dict(request_options.pop("params", {}))
        headers = dict(request_options.pop("headers", {}))
        for parameter in operation.get("parameters", []):
            name = parameter["name"]
            value = arguments.get(name, MISSING)
            if value is MISSING:
                if parameter.get("required"):
                    raise ValueError(f"Missing required parameter: {name}")
                continue
            value = serialize(value)
            if isinstance(value, bool):
                value = str(value).lower()
            if parameter["in"] == "path":
                path = path.replace("{" + name + "}", quote(str(value), safe=""))
            elif parameter["in"] == "header":
                headers[name] = str(value)
            else:
                params[name] = value
        if "requestBody" in operation:
            definition = operation["requestBody"]
            if body is MISSING and definition.get("required"):
                raise ValueError("This operation requires a request body.")
            if body is not MISSING:
                content = definition["content"]
                media_type = next(iter(content))
                # Normalize models
                payload = serialize(convert(serialize(body), content[media_type]["schema"]))
                request_options["data" if media_type == "application/x-www-form-urlencoded" else "json"] = payload
        base_url = self.requester._api
        if operation.get("servers", [{}])[0].get("url") == "/":
            url = urlsplit(base_url)
            base_url = urlunsplit((url.scheme, url.netloc, "", "", ""))
        # Preserve compression
        binary_download = any("application/gzip" in definition.get("content", {}) for status, definition in operation["responses"].items() if status.startswith("2"))
        if binary_download:
            request_options.setdefault("auto_decompress", False)
        response = await self.requester._request(operation["method"], path, _base_url=base_url, params=params, headers=headers, **request_options)
        try:
            raw = await response.read()
            meta = None
            content_type = response.content_type
            response_definition = operation["responses"].get(str(response.status), {})
            definition = response_definition.get("content", {}).get(content_type, {})
            if not raw:
                data = None
            elif content_type == "application/json" or content_type.endswith("+json"):
                payload = await response.json()
                schema = definition.get("schema", {})
                properties = schema.get("properties", {})
                if 200 <= response.status < 300 and "data" in properties and "meta" in properties:
                    data = convert(payload["data"], properties["data"])
                    meta = convert(payload.get("meta"), properties["meta"])
                else:
                    data = convert(payload, schema)
            elif content_type == "text/csv":
                text = await response.text()
                data = CSVDocument(text, content_type, [convert(row) for row in csv.DictReader(io.StringIO(text.lstrip("\ufeff")))])
            elif content_type.startswith("text/"):
                data = TextDocument(await response.text(), content_type)
            else:
                data = Download(raw, content_type, response.content_disposition.filename if response.content_disposition else None)
            result = APIResponse(response.status, dict(response.headers), raw, data, meta)
            if response.status >= 400:
                from .exceptions import APIError
                raise APIError(result)
            return result if detailed else data
        finally:
            response.close()

    async def get(self, path: str = "", **kwargs: Any) -> Any:
        return await self.request("GET", path, **kwargs)

    async def post(self, path: str = "", **kwargs: Any) -> Any:
        return await self.request("POST", path, **kwargs)

    async def put(self, path: str = "", **kwargs: Any) -> Any:
        return await self.request("PUT", path, **kwargs)

    async def patch(self, path: str = "", **kwargs: Any) -> Any:
        return await self.request("PATCH", path, **kwargs)

    async def delete(self, path: str = "", **kwargs: Any) -> Any:
        return await self.request("DELETE", path, **kwargs)
