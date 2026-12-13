import csv
import io
import json
from types import TracebackType
from typing import Any
from urllib.parse import quote, urlsplit, urlunsplit

import aiohttp

from .api import APIMethods
from .cache import _Cache
from .enums import County
from .http import Requester
from .model import (
    APIResponse,
    CSVDocument,
    Download,
    TextDocument,
    convert,
    serialize,
)
from .models.auth import GetTokenBody, Token
from .models.error import Error, OAuthError
from .utils import MISSING

_CACHE_PREFIX = "response:"


class Client(APIMethods):
    """Async API client"""

    def __init__(self, client_id: str | None = None, client_secret: str | None = None, *, timeout: int | float = 300, cache_ttl: int | float | None = 600) -> None:
        if (client_id is None) != (client_secret is None):
            raise ValueError("client_id and client_secret must be provided together.")
        if client_id is not None and (not client_id.strip() or not client_secret.strip()):
            raise ValueError("client_id and client_secret must be non-empty strings.")
        self._credentials = (client_id, client_secret) if client_id is not None else None
        if cache_ttl is not None and (isinstance(cache_ttl, bool) or cache_ttl <= 0):
            raise ValueError("cache_ttl must be greater than zero or None.")
        self._requester = Requester(timeout)
        self._cache = _Cache()
        self._cache_ttl = cache_ttl

    @property
    def closed(self) -> bool:
        return self._requester.closed

    def _ensure_session(self) -> None:
        """Open a session only when closed"""
        if self.closed:
            self._requester.init()

    async def start(self) -> "Client":
        """Open or reuse the session"""
        if not self.closed:
            return self
        self._ensure_session()
        try:
            if self._credentials is not None:
                await self._authenticate(*self._credentials)
        except BaseException:
            await self.close()
            raise
        return self

    async def stop(self) -> None:
        """Close the session"""
        await self.close()

    async def close(self) -> None:
        await self._requester.close()
        self._cache.clear()

    def clear_cache(self) -> None:
        """Drop all cached API responses"""
        self._cache.clear(prefix=_CACHE_PREFIX)

    async def _authenticate(self, client_id: str, client_secret: str, *, timeout: int | float = 30) -> Token:
        """Authenticate and cache credentials"""
        if timeout <= 0:
            raise ValueError("timeout must be greater than zero.")
        token = await self.get_token(body=GetTokenBody(grant_type="client_credentials", client_id=client_id, client_secret=client_secret), timeout=aiohttp.ClientTimeout(total=timeout))
        if not isinstance(token, Token) or token.token_type != "Bearer" or not token.access_token:
            raise ValueError("Expected a non-empty Bearer token response.")
        self._requester.set_token(token.access_token)
        self._cache.set("auth.credentials", GetTokenBody(grant_type="client_credentials", client_id=client_id, client_secret=client_secret), force=True)
        self._cache.set("auth.token", token, force=True)
        return token

    async def refresh_token(self, *, timeout: int | float = 30) -> Token:
        """Refresh the cached token"""
        credentials = self._cache.get("auth.credentials")
        if not isinstance(credentials, GetTokenBody):
            raise RuntimeError("Start a Client with client_id and client_secret before refreshing the token.")
        if not isinstance(credentials.client_id, str) or not isinstance(credentials.client_secret, str):
            raise ValueError("Cached credentials must contain a client ID and secret.")
        return await self._authenticate(credentials.client_id, credentials.client_secret, timeout=timeout)

    async def __aenter__(self) -> "Client":
        return await self.start()

    async def __aexit__(self, exc_type: type[BaseException] | None, exc_value: BaseException | None, traceback: TracebackType | None) -> None:
        await self.close()

    async def _request(self, method: str, path: str = "", **kwargs: Any) -> Any:
        """Send a request"""
        _, data = await self._requester.request(method, path, **kwargs)
        return convert(data)

    async def _call_operation(self, method: str, path: str, arguments: dict[str, Any], *, parameters: tuple[tuple[str, str, bool], ...] = (), response_type: Any = Any, meta_type: Any = None, body: Any = MISSING, body_type: Any = Any, body_required: bool = False, form: bool = False, origin: bool = False, binary: bool = False, detailed: bool = False, force: bool = False, **request_options: Any) -> Any:
        params = dict(request_options.pop("params", {}))
        headers = dict(request_options.pop("headers", {}))
        for name, location, required in parameters:
            value = arguments.get(name, MISSING)
            if value is MISSING:
                if required:
                    raise ValueError(f"Missing required parameter: {name}")
                continue
            if name == "county" and isinstance(value, County):
                value = value.code
            else:
                value = serialize(value)
            if isinstance(value, bool):
                value = str(value).lower()
            if location == "path":
                path = path.replace("{" + name + "}", quote(str(value), safe=""))
            elif location == "header":
                headers[name] = str(value)
            else:
                params[name] = value
        if body is MISSING and body_required:
            raise ValueError("This operation requires a request body.")
        if body is not MISSING:
            payload = serialize(convert(serialize(body), body_type))
            request_options["data" if form else "json"] = payload
        base_url = self._requester._api
        if origin:
            url = urlsplit(base_url)
            base_url = urlunsplit((url.scheme, url.netloc, "", "", ""))
        # Serve GET responses from the cache until they expire, unless forced
        cache_key = None
        if method == "GET" and self._cache_ttl is not None:
            cache_key = _CACHE_PREFIX + json.dumps([base_url, path, params, headers], sort_keys=True, default=str)
            cached = MISSING if force else self._cache.get(cache_key, default=MISSING)
            if isinstance(cached, APIResponse):
                return cached if detailed else cached.data
        # Preserve compression
        if binary:
            request_options.setdefault("auto_decompress", False)
        response = await self._requester._request(method, path, _base_url=base_url, params=params, headers=headers, **request_options)
        try:
            raw = await response.read()
            meta = None
            content_type = response.content_type
            if not raw:
                data = None
            elif content_type == "application/json" or content_type.endswith("+json"):
                payload = await response.json()
                if response.status >= 400:
                    data = convert(payload, OAuthError if path == "/auth/token" else Error)
                elif 200 <= response.status < 300 and meta_type is not None:
                    data = convert(payload["data"], response_type)
                    meta = convert(payload.get("meta"), meta_type)
                else:
                    data = convert(payload, response_type)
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
            if cache_key is not None and 200 <= response.status < 300:
                self._cache.purge()
                self._cache.set(cache_key, result, force=True, ttl=self._cache_ttl)
            return result if detailed else data
        finally:
            response.close()

    async def _get(self, path: str = "", **kwargs: Any) -> Any:
        return await self._request("GET", path, **kwargs)

    async def _post(self, path: str = "", **kwargs: Any) -> Any:
        return await self._request("POST", path, **kwargs)

    async def _put(self, path: str = "", **kwargs: Any) -> Any:
        return await self._request("PUT", path, **kwargs)

    async def _patch(self, path: str = "", **kwargs: Any) -> Any:
        return await self._request("PATCH", path, **kwargs)

    async def _delete(self, path: str = "", **kwargs: Any) -> Any:
        return await self._request("DELETE", path, **kwargs)
