import ast
import importlib
import inspect
import pkgutil
import tokenize
from pathlib import Path
from typing import get_type_hints

import pytest

import tw_dashboard
from tw_dashboard.api import APIMethods
from tw_dashboard.exceptions import APIError, RequesterException
from tw_dashboard.model import APIResponse


def test_exports_and_annotations_resolve():
    modules = [tw_dashboard]
    modules.extend(importlib.import_module(item.name) for item in pkgutil.walk_packages(tw_dashboard.__path__, tw_dashboard.__name__ + "."))
    for module in modules:
        for name in getattr(module, "__all__", ()):
            assert hasattr(module, name), (module.__name__, name)
        for value in vars(module).values():
            if (inspect.isclass(value) or inspect.isfunction(value)) and value.__module__ == module.__name__:
                get_type_hints(value)
                if inspect.isclass(value):
                    for member in vars(value).values():
                        if isinstance(member, (classmethod, staticmethod)):
                            member = member.__func__
                        elif isinstance(member, property):
                            member = member.fget
                        if inspect.isfunction(member):
                            get_type_hints(member)


def test_operation_base_requires_implementation():
    with pytest.raises(TypeError):
        APIMethods()
    assert not inspect.isabstract(tw_dashboard.Client)


def test_source_functions_have_annotations():
    root = Path(__file__).resolve().parents[1] / "src"
    for path in root.rglob("*.py"):
        for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
            if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                continue
            assert node.returns is not None, (path, node.name)
            arguments = [*node.args.posonlyargs, *node.args.args, *node.args.kwonlyargs]
            arguments.extend(arg for arg in (node.args.vararg, node.args.kwarg) if arg is not None)
            for argument in arguments:
                if argument.arg not in {"self", "cls"}:
                    assert argument.annotation is not None, (path, node.name, argument.arg)


def test_api_error_types_and_response():
    assert get_type_hints(APIError.__init__) == {"response": APIResponse, "return": type(None)}
    hints = get_type_hints(APIError)
    assert hints["response"] is APIResponse
    assert hints["status"] is int
    response = APIResponse(401, {}, b"", {"error": "invalid_client"})
    error = APIError(response)
    assert isinstance(error, RequesterException)
    assert error.response is response
    assert error.data is response.data
    assert error.status == 401


def test_short_docs_and_comments():
    root = Path(__file__).resolve().parents[1]
    for path in (root / "src").rglob("*.py"):
        text = path.read_text(encoding="utf-8")
        for node in ast.walk(ast.parse(text)):
            if isinstance(node, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)):
                doc = ast.get_docstring(node)
                if doc:
                    assert "\n" not in doc, (path, getattr(node, "name", ""))
                    assert len(doc) <= 72, (path, doc)
                    assert not doc.endswith("."), (path, doc)
        with path.open("rb") as source:
            for token in tokenize.tokenize(source.readline):
                if token.type == tokenize.COMMENT:
                    assert not token.string.rstrip().endswith("."), (path, token.string)