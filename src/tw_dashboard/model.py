"""API objects and conversion"""

from __future__ import annotations

import json
import keyword
import re
from dataclasses import dataclass, field
from datetime import date, datetime
from functools import lru_cache
from importlib.resources import files
from typing import Any, ClassVar, TypeVar

from .utils import MISSING

ModelT = TypeVar("ModelT", bound="DataObject")

@lru_cache(maxsize=1)
def api_schema() -> dict[str, Any]:
    return json.loads(files("tw_dashboard").joinpath("_schema.json").read_text(encoding="utf-8"))


def attribute_name(name: str) -> str:
    if "-" in name:
        name = name.lower()
    name = re.sub(r"\W", "_", name)
    if not name or name[0].isdigit():
        name = "field_" + name
    return name + "_" if keyword.iskeyword(name) or name == "license" else name


def schema_properties(schema: dict[str, Any]) -> tuple[dict[str, Any], set[str]]:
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


def serialize(value: Any) -> Any:
    if isinstance(value, DataObject):
        return value.to_dict()
    if isinstance(value, (datetime, date)):
        return value.isoformat()
    if isinstance(value, dict):
        return {key: serialize(item) for key, item in value.items() if item is not MISSING}
    if isinstance(value, (list, tuple)):
        return [serialize(item) for item in value]
    return value


def convert(value: Any, schema: dict[str, Any] | None = None) -> Any:
    from .models import MODEL_REGISTRY

    schema = schema or {}
    if value is None:
        return None
    if "$ref" in schema:
        cls = MODEL_REGISTRY[schema["$ref"].split("/")[-1]]
        return cls.from_dict(value)
    for union in ("anyOf", "oneOf"):
        if union in schema:
            for part in schema[union]:
                try:
                    return convert(value, part)
                except (ValueError, TypeError, KeyError):
                    continue
            raise ValueError("Value does not match any schema alternative.")
    if isinstance(value, dict):
        if schema:
            properties, _ = schema_properties(schema)
            extra = schema.get("additionalProperties", {})
            result = DataObject()
            result.additional_properties = {key: convert(item, properties.get(key, extra if isinstance(extra, dict) else {})) for key, item in value.items()}
            return result
        return DataObject.from_dict(value)
    if isinstance(value, list):
        return [convert(item, schema.get("items", {})) for item in value]
    if schema.get("format") == "date-time" and isinstance(value, str):
        return datetime.fromisoformat(value.replace("Z", "+00:00"))
    if schema.get("format") == "date" and isinstance(value, str):
        return date.fromisoformat(value)
    return value


@dataclass(kw_only=True)
class DataObject:
    """API data object"""

    __schema_name__: ClassVar[str | None] = None
    additional_properties: dict[str, Any] = field(default_factory=dict, init=False, repr=False)

    @classmethod
    def from_dict(cls: type[ModelT], data: dict[str, Any]) -> ModelT:
        if not isinstance(data, dict):
            raise TypeError(f"{cls.__name__} requires an object, got {type(data).__name__}.")
        schema = api_schema()["schemas"].get(cls.__schema_name__, {})
        properties, required = schema_properties(schema)
        missing = required - data.keys()
        if missing:
            raise ValueError(f"{cls.__name__} missing required fields: {sorted(missing)}")
        values = {attribute_name(key): convert(value, properties[key]) for key, value in data.items() if key in properties}
        result = cls(**values)
        extra_schema = schema.get("additionalProperties", {})
        result.additional_properties = {key: convert(value, extra_schema if isinstance(extra_schema, dict) else {}) for key, value in data.items() if key not in properties}
        return result

    def to_dict(self) -> dict[str, Any]:
        schema = api_schema()["schemas"].get(self.__schema_name__, {})
        properties, _ = schema_properties(schema)
        result = serialize(self.additional_properties)
        for key in properties:
            value = getattr(self, attribute_name(key))
            if value is not MISSING:
                result[key] = serialize(value)
        return result

    def __getattr__(self, name: str) -> Any:
        extra = self.__dict__.get("additional_properties", {})
        if name in extra:
            return extra[name]
        raise AttributeError(f"{type(self).__name__!s} has no attribute {name!r}")

    def __getitem__(self, key: str) -> Any:
        properties, _ = schema_properties(api_schema()["schemas"].get(self.__schema_name__, {}))
        if key in properties:
            return getattr(self, attribute_name(key))
        return self.additional_properties[key]

    def __eq__(self, other: object) -> bool:
        if isinstance(other, DataObject):
            return type(self) is type(other) and self.to_dict() == other.to_dict()
        return NotImplemented


@dataclass
class APIResponse:
    """Detailed API response"""

    status: int
    headers: dict[str, str]
    content: bytes
    data: Any
    meta: Any = None


@dataclass
class TextDocument:
    content: str
    media_type: str


@dataclass
class CSVDocument(TextDocument):
    """CSV rows"""

    rows: list[DataObject]


@dataclass
class Download:
    content: bytes
    media_type: str
    filename: str | None = None