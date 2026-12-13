import asyncio
import copy
import json
import unittest
from unittest.mock import patch

import aiohttp
from aiohttp import web

from tw_dashboard import (
    Client,
    MethodNotFound,
    Requester,
    ResponseClosed,
    SessionClosed,
    SessionExists,
)
from tw_dashboard.cache import _Cache
from tw_dashboard.utils import MISSING


class CacheTests(unittest.TestCase):
    def test_cache_operations(self):
        cache = _Cache()
        cache.set("key", None)
        self.assertIn("key", cache)
        self.assertIsNone(cache.get("key"))
        with self.assertRaises(KeyError):
            cache.set("key", 2)
        cache.set("key", 2, force=True)
        snapshot = copy.copy(cache)
        snapshot["key"] = 3
        self.assertEqual(cache.pop("key"), 2)
        with self.assertRaises(KeyError):
            cache.pop("key")
        self.assertIsNone(cache.pop("key", default=None))
        with self.assertRaises(KeyError):
            cache.remove("key")
        cache.remove("key", force=True)
        cache.set("key", 1)
        cache.remove("key")
        self.assertEqual(cache.get("missing", default=5), 5)
        cache.set("key", 1)
        cache.clear()
        self.assertEqual(len(cache), 0)

    def test_cache_ttl(self):
        cache = _Cache()
        with patch("tw_dashboard.cache.time.monotonic", return_value=100.0) as clock:
            cache.set("short", 1, ttl=10)
            cache.set("forever", 2)
            cache.set("response:a", 3, ttl=600)
            with self.assertRaises(KeyError):
                cache.set("short", 4, ttl=10)
            clock.return_value = 109.9
            self.assertEqual(cache.get("short"), 1)
            clock.return_value = 110.0
            self.assertNotIn("short", cache)
            self.assertEqual(cache.get("short", default=5), 5)
            with self.assertRaises(KeyError):
                cache.pop("short")
            cache.set("short", 6, ttl=10)
            self.assertEqual(len(cache), 3)
            clock.return_value = 1000.0
            self.assertEqual(len(cache), 1)
            self.assertEqual(cache.get("forever"), 2)
            cache.set("response:b", 7, ttl=600)
            cache.clear(prefix="response:")
            self.assertEqual(copy.copy(cache), {"forever": 2})
        for ttl in (0, -1):
            with self.assertRaises(ValueError):
                cache.set("key", 1, ttl=ttl)

    def test_missing_sentinel(self):
        self.assertFalse(MISSING)
        self.assertEqual(repr(MISSING), "...")
        self.assertIs(copy.copy(MISSING), MISSING)
        self.assertIs(copy.deepcopy(MISSING), MISSING)

    def test_configuration(self):
        self.assertEqual(Requester()._api, "https://dashboard.tw/api/v1")
        for timeout in (0, -1):
            with self.assertRaises(ValueError):
                Requester(timeout)
        first, second = Client(), Client()
        for credentials in (
            {"client_id": "id"},
            {"client_secret": "secret"},
            {"client_id": "", "client_secret": "secret"},
            {"client_id": "id", "client_secret": " "},
        ):
            with self.subTest(credentials=credentials), self.assertRaises(ValueError):
                Client(**credentials)
        for ttl in (0, -1, True):
            with self.subTest(cache_ttl=ttl), self.assertRaises(ValueError):
                Client(cache_ttl=ttl)
        self.assertEqual(Client()._cache_ttl, 600)
        self.assertIsNone(Client(cache_ttl=None)._cache_ttl)
        first._cache.set("key", 1)
        self.assertNotIn("key", second._cache)


class HTTPTests(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self):
        app = web.Application()
        app.router.add_route("*", "/api/v1/{path:.*}", self.handle)
        self.runner = web.AppRunner(app)
        await self.runner.setup()
        self.site = web.TCPSite(self.runner, "127.0.0.1", 0)
        await self.site.start()
        port = self.site._server.sockets[0].getsockname()[1]
        self.base_url = f"http://127.0.0.1:{port}/api/v1/"
        original_init = Requester.__init__

        def init_requester(requester, *args, **kwargs):
            original_init(requester, *args, **kwargs)
            requester._api = self.base_url.rstrip("/")

        patcher = patch.object(Requester, "__init__", init_requester)
        patcher.start()
        self.addCleanup(patcher.stop)

    async def asyncTearDown(self):
        await self.runner.cleanup()

    async def handle(self, request):
        path = request.match_info["path"]
        if path == "error":
            return web.Response(status=400, text="bad request")
        if path == "empty":
            return web.Response(status=204)
        if path == "empty200":
            return web.Response()
        if path == "text":
            return web.Response(text="not JSON")
        if path == "invalid":
            return web.Response(text="{", content_type="application/json")
        if path == "slow":
            await asyncio.sleep(0.1)
        return web.json_response(
            {
                "method": request.method,
                "path": request.path,
                "query": dict(request.query),
                "auth": request.headers.get("Authorization"),
                "body": await request.json() if request.can_read_body else None,
            }
        )

    async def test_methods_and_parameters(self):
        async with Client() as client:
            client._requester.set_token("secret")
            for method in ("get", "post", "put", "patch", "delete"):
                data = await getattr(client, "_" + method)(
                    "/echo", params={"page": "2"}, json={"value": 1}
                )
                self.assertEqual(data["method"], method.upper())
                self.assertEqual(data["path"], "/api/v1/echo")
                self.assertEqual(data.query.to_dict(), {"page": "2"})
                self.assertEqual(data.body.to_dict(), {"value": 1})
                self.assertEqual(data["auth"], "Bearer secret")
            status, data = await client._requester.request("options", "echo")
            self.assertEqual(status, 200)
            self.assertEqual(data["method"], "OPTIONS")
            self.assertIsNone(await client._request("HEAD", "echo"))
        self.assertTrue(client.closed)

    async def test_lifecycle(self):
        requester = Requester()
        self.assertTrue(requester.closed)
        with self.assertRaises(SessionClosed):
            await requester.request("GET")
        await requester.close()
        async with requester:
            with self.assertRaises(SessionExists):
                requester.init()
            self.assertEqual(requester._session.timeout.total, 300)
        await requester.close()
        async with requester:
            self.assertEqual((await requester.request("GET", "echo"))[0], 200)
        client = Client()
        with self.assertRaises(RuntimeError):
            async with client:
                raise RuntimeError("caller failed")
        self.assertTrue(client.closed)

    async def test_start_stop(self):
        client = Client()
        self.addAsyncCleanup(client.close)
        self.assertTrue(client.closed)
        self.assertIs(await client.start(), client)
        self.assertFalse(client.closed)
        session = client._requester._session
        self.assertIs(await client.start(), client)
        self.assertIs(client._requester._session, session)
        self.assertIs(await client.__aenter__(), client)
        self.assertIs(client._requester._session, session)
        self.assertIsNone(await client._request("HEAD", "echo"))
        client._cache.set("key", "value")
        await client.stop()
        self.assertTrue(client.closed)
        self.assertTrue(session.closed)
        self.assertEqual(len(client._cache), 0)
        await client.stop()
        await client.start()
        self.assertFalse(client.closed)
        self.assertIsNot(client._requester._session, session)
        self.assertIsNone(await client._request("HEAD", "echo"))
        await client.stop()
        self.assertTrue(client.closed)

    async def test_errors_and_empty_bodies(self):
        async with Requester() as requester:
            for path in ("empty", "empty200"):
                self.assertIsNone((await requester.request("GET", path))[1])
            with self.assertRaises(aiohttp.ClientResponseError) as caught:
                await requester.request("GET", "error")
            self.assertEqual(caught.exception.status, 400)
            with self.assertRaises(aiohttp.ContentTypeError):
                await requester.request("GET", "text")
            with self.assertRaises(json.JSONDecodeError):
                await requester.request("GET", "invalid")
            with self.assertRaises(MethodNotFound):
                await requester.request("TRACE", "echo")
            for path in ("https://example.com", "//example.com"):
                with self.assertRaises(ValueError):
                    await requester.request("GET", path)
            self.assertEqual((await requester.request("GET", "echo"))[0], 200)

    async def test_timeout(self):
        async with Requester(0.01) as requester:
            self.assertEqual(requester._session.timeout.total, 0.01)
            with self.assertRaises(asyncio.TimeoutError):
                await requester.request("GET", "slow")

    async def test_response_release(self):
        from unittest.mock import AsyncMock, Mock

        requester = Requester()
        response = Mock()
        response.status = 200
        response.method = "GET"
        response.closed = True
        response.read = AsyncMock(return_value=b"{}")
        response.json = AsyncMock(return_value={})
        self.assertEqual(await requester._handle_response(response), (200, {}))
        response.close.assert_called_once_with()
        response.close.reset_mock()
        response.read.side_effect = aiohttp.ClientConnectionError("closed")
        with self.assertRaises(ResponseClosed):
            await requester._handle_response(response)
        response.close.assert_called_once_with()
