"""API objects and conversion"""

from __future__ import annotations

import keyword
import re
from dataclasses import MISSING as DATACLASS_MISSING
from dataclasses import dataclass, field, fields
from datetime import date, datetime
from functools import cache
from types import UnionType
from typing import Any, Literal, TypeVar, Union, get_args, get_origin, get_type_hints

from .utils import MISSING

ModelT = TypeVar("ModelT", bound="DataObject")

@cache
def model_fields(cls: type[DataObject]) -> dict[str, tuple[str, Any, bool]]:
    hints = get_type_hints(cls)
    return {item.name.removesuffix("_"): (item.name, hints[item.name], item.default is DATACLASS_MISSING and item.default_factory is DATACLASS_MISSING) for item in fields(cls) if item.init}


def attribute_name(name: str) -> str:
    if "-" in name:
        name = name.lower()
    name = re.sub(r"\W", "_", name)
    if not name or name[0].isdigit():
        name = "field_" + name
    return name + "_" if keyword.iskeyword(name) or name == "license" else name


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


def convert(value: Any, target: Any = Any) -> Any:
    if value is None:
        return None
    origin = get_origin(target)
    if origin in (Union, UnionType):
        for part in get_args(target):
            if part is type(None) or part is type(MISSING):
                continue
            try:
                return convert(value, part)
            except (ValueError, TypeError, KeyError):
                continue
        raise ValueError("Value does not match any type alternative.")
    if origin is Literal:
        return value
    if isinstance(target, type) and issubclass(target, DataObject):
        return target.from_dict(value)
    if isinstance(value, dict):
        return DataObject.from_dict(value)
    if isinstance(value, list):
        args = get_args(target)
        return [convert(item, args[0] if origin is list and args else Any) for item in value]
    if target is datetime and isinstance(value, str):
        return datetime.fromisoformat(value.replace("Z", "+00:00"))
    if target is date and isinstance(value, str):
        return date.fromisoformat(value)
    return value


@dataclass(kw_only=True)
class DataObject:
    """API data object"""

    additional_properties: dict[str, Any] = field(default_factory=dict, init=False, repr=False)

    @classmethod
    def from_dict(cls: type[ModelT], data: dict[str, Any]) -> ModelT:
        if not isinstance(data, dict):
            raise TypeError(f"{cls.__name__} requires an object, got {type(data).__name__}.")
        properties = model_fields(cls)
        missing = {key for key, (_, _, required) in properties.items() if required} - data.keys()
        if missing:
            raise ValueError(f"{cls.__name__} missing required fields: {sorted(missing)}")
        values = {properties[key][0]: convert(value, properties[key][1]) for key, value in data.items() if key in properties}
        result = cls(**values)
        result.additional_properties = {key: convert(value) for key, value in data.items() if key not in properties}
        return result

    def to_dict(self) -> dict[str, Any]:
        properties = model_fields(type(self))
        result = serialize(self.additional_properties)
        for key, (name, _, _) in properties.items():
            value = getattr(self, name)
            if value is not MISSING:
                result[key] = serialize(value)
        return result

    def __getattr__(self, name: str) -> Any:
        extra = self.__dict__.get("additional_properties", {})
        if name in extra:
            return extra[name]
        raise AttributeError(f"{type(self).__name__!s} has no attribute {name!r}")

    def __getitem__(self, key: str) -> Any:
        properties = model_fields(type(self))
        if key in properties:
            return getattr(self, properties[key][0])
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