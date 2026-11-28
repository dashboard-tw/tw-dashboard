from typing import Any

from .utils import MISSING


class CacheManager:
    def __init__(self) -> None:
        self._data: dict[str, Any] = {}

    def set(self, key: str, value: Any, *, force: bool = False) -> None:
        if not force and key in self._data:
            raise KeyError("Key already in the cache.")

        self._data[key] = value

    def get(self, key: str, *, default: Any = None) -> Any:
        return self._data.get(key, default)

    def remove(self, key: str, *, force: bool = False) -> None:
        if not force and key not in self._data:
            raise KeyError("Key not in the cache.")

        self._data.pop(key, None)

    def pop(self, key: str, *, default: Any = MISSING) -> Any:
        if default is MISSING:
            return self._data.pop(key)

        return self._data.pop(key, default)

    def clear(self) -> None:
        self._data.clear()

    def __contains__(self, key: str) -> bool:
        return key in self._data

    def __len__(self) -> int:
        return len(self._data)

    def __copy__(self) -> dict[str, Any]:
        return self._data.copy()


GlobalCache = CacheManager()
