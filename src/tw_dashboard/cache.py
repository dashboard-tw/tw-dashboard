import time
from typing import Any

from .utils import MISSING


class _Cache:
    def __init__(self) -> None:
        # key -> (value, expires_at); expires_at is None for entries that never expire
        self._data: dict[str, tuple[Any, float | None]] = {}

    def _expired(self, key: str) -> bool:
        entry = self._data.get(key)
        if entry is None:
            return False
        expires_at = entry[1]
        if expires_at is not None and time.monotonic() >= expires_at:
            del self._data[key]
            return True
        return False

    def set(self, key: str, value: Any, *, force: bool = False, ttl: int | float | None = None) -> None:
        if ttl is not None and ttl <= 0:
            raise ValueError("ttl must be greater than zero.")
        if not force and key in self:
            raise KeyError("Key already in the cache.")

        self._data[key] = (value, None if ttl is None else time.monotonic() + ttl)

    def get(self, key: str, *, default: Any = None) -> Any:
        if key not in self:
            return default
        return self._data[key][0]

    def remove(self, key: str, *, force: bool = False) -> None:
        if not force and key not in self:
            raise KeyError("Key not in the cache.")

        self._data.pop(key, None)

    def pop(self, key: str, *, default: Any = MISSING) -> Any:
        if key not in self:
            if default is MISSING:
                raise KeyError(key)
            return default

        return self._data.pop(key)[0]

    def purge(self) -> None:
        """Drop expired entries"""
        for key in list(self._data):
            self._expired(key)

    def clear(self, *, prefix: str | None = None) -> None:
        if prefix is None:
            self._data.clear()
            return
        for key in [key for key in self._data if key.startswith(prefix)]:
            del self._data[key]

    def __contains__(self, key: str) -> bool:
        return key in self._data and not self._expired(key)

    def __len__(self) -> int:
        self.purge()
        return len(self._data)

    def __copy__(self) -> dict[str, Any]:
        self.purge()
        return {key: value for key, (value, _) in self._data.items()}
