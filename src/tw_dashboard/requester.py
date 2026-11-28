from types import TracebackType
from typing import Any
from urllib.parse import urlsplit

import aiohttp

from .exceptions import MethodNotFound, ResponseClosed, SessionClosed, SessionExists


class Requester:
    """Async HTTP requester"""

    def __init__(self, timeout: int | float = 300, *, base_url: str = "https://dashboard.tw/api/v1", token: str | None = None) -> None:
        url = urlsplit(base_url)
        if url.scheme not in {"http", "https"} or not url.netloc:
            raise ValueError("base_url must be an absolute HTTP(S) URL.")
        if url.query or url.fragment or url.username is not None:
            raise ValueError("base_url cannot contain credentials, query, or fragment.")
        if timeout <= 0:
            raise ValueError("timeout must be greater than zero.")
        self._timeout = aiohttp.ClientTimeout(total=timeout)
        self._session: aiohttp.ClientSession | None = None
        self._api = base_url.rstrip("/")
        self._token = token

    @property
    def closed(self) -> bool:
        return self._session is None or self._session.closed

    def set_token(self, token: str | None) -> None:
        """Set the Bearer token"""
        self._token = token
        session = self._session
        if session is not None and not session.closed:
            if token:
                session.headers["Authorization"] = f"Bearer {token}"
            else:
                session.headers.pop("Authorization", None)

    def init(self) -> None:
        """Open the session"""
        if not self.closed:
            raise SessionExists("Requester session is already open.")
        headers = {"Authorization": f"Bearer {self._token}"} if self._token else {}
        self._session = aiohttp.ClientSession(timeout=self._timeout, headers=headers)

    async def close(self) -> None:
        """Close the session"""
        if self._session is not None and not self._session.closed:
            await self._session.close()

    async def __aenter__(self) -> "Requester":
        self.init()
        return self

    async def __aexit__(self, exc_type: type[BaseException] | None, exc_value: BaseException | None, traceback: TracebackType | None) -> None:
        await self.close()

    async def _request(self, method: str, path: str = "", **kwargs: Any) -> aiohttp.ClientResponse:
        method = method.upper()
        if method not in {"GET", "POST", "PUT", "PATCH", "DELETE", "HEAD", "OPTIONS"}:
            raise MethodNotFound(f"Unsupported HTTP method: {method}")
        session = self._session
        if session is None or session.closed:
            raise SessionClosed("Initialize the requester before making a request.")
        url = urlsplit(path)
        if url.scheme or url.netloc or path.startswith("//"):
            raise ValueError("path must be relative to the API base URL.")
        base_url = kwargs.pop("_base_url", self._api)
        return await session.request(method, f"{base_url}/{path.lstrip('/')}", **kwargs)

    async def _handle_response(self, response: aiohttp.ClientResponse) -> tuple[int, Any]:
        try:
            response.raise_for_status()
            if response.status in {204, 205} or response.method == "HEAD":
                return response.status, None
            try:
                body = await response.read()
            except aiohttp.ClientConnectionError as exc:
                if response.closed:
                    raise ResponseClosed(
                        "Response body is no longer available."
                    ) from exc
                raise
            return response.status, await response.json() if body else None
        finally:
            response.close()

    async def request(self, method: str, path: str = "", **kwargs: Any) -> tuple[int, Any]:
        response = await self._request(method, path, **kwargs)
        return await self._handle_response(response)
