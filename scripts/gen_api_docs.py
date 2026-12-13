"""Generate docs/api-reference.md from src/tw_dashboard/api.py.

Usage:
    python scripts/gen_api_docs.py          # write docs/api-reference.md
    python scripts/gen_api_docs.py --check  # exit 1 if the file is out of date

Only the standard library is used (the source is parsed with ``ast``), so this
runs without installing the package.
"""
from __future__ import annotations

import argparse
import ast
import sys
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACKAGE = ROOT / "src" / "tw_dashboard"
API_FILE = PACKAGE / "api.py"
MODELS_DIR = PACKAGE / "models"
OUTPUT = ROOT / "docs" / "api-reference.md"

# Parameters every operation has; documented once in the header instead of per method.
COMMON_PARAMS = {"detailed", "force", "if_none_match"}

CATEGORY_TITLES = {
    "weather": "天氣 weather",
    "environment": "環境 environment",
    "disaster": "災害 disaster",
    "energy": "能源 energy",
    "transport": "交通 transport",
    "economy": "經濟 economy",
    "agriculture": "農業 agriculture",
    "health": "健康 health",
    "society": "社會 society",
    "facilities": "設施 facilities",
}
OTHER_CATEGORY = "其他 other"

# Order of operation kinds inside one dataset.
KIND_ORDER = ("describe", "latest", "history", "sites", "download_index", "download")


@dataclass
class Param:
    name: str
    annotation: str
    required: bool


@dataclass
class Operation:
    name: str
    http_method: str
    path: str
    params: list[Param]
    returns: str
    doc: str


@dataclass
class Dataset:
    key: str
    operations: dict[str, Operation] = field(default_factory=dict)
    others: list[Operation] = field(default_factory=list)
    category: str | None = None


def _unparse(node: ast.AST | None) -> str:
    return "Any" if node is None else ast.unparse(node)


def _clean_annotation(node: ast.AST | None) -> str:
    """Drop the internal ``_Missing`` sentinel from ``X | _Missing``."""
    parts = [p.strip() for p in _unparse(node).split(" | ") if p.strip() != "_Missing"]
    return " | ".join(parts) or "Any"


def parse_operations() -> list[Operation]:
    tree = ast.parse(API_FILE.read_text(encoding="utf-8"))
    cls = next(n for n in tree.body if isinstance(n, ast.ClassDef) and n.name == "APIMethods")
    operations: list[Operation] = []
    for node in cls.body:
        if not isinstance(node, ast.AsyncFunctionDef) or node.name.startswith("_"):
            continue
        call = next(
            (
                n
                for n in ast.walk(node)
                if isinstance(n, ast.Call)
                and isinstance(n.func, ast.Attribute)
                and n.func.attr == "_call_operation"
            ),
            None,
        )
        if call is None or len(call.args) < 2:
            continue
        http_method = ast.literal_eval(call.args[0])
        path = ast.literal_eval(call.args[1])
        kwonly = node.args.kwonlyargs
        defaults = node.args.kw_defaults
        params = [
            Param(arg.arg, _clean_annotation(arg.annotation), default is None)
            for arg, default in zip(kwonly, defaults)
            if arg.arg not in COMMON_PARAMS
        ]
        operations.append(
            Operation(
                name=node.name,
                http_method=http_method,
                path=path,
                params=params,
                returns=_unparse(node.returns),
                doc=(ast.get_docstring(node) or "").strip(),
            )
        )
    return operations


def model_categories() -> dict[str, str]:
    """Map model class name -> module (category) name."""
    mapping: dict[str, str] = {}
    for file in sorted(MODELS_DIR.glob("*.py")):
        if file.stem == "__init__":
            continue
        tree = ast.parse(file.read_text(encoding="utf-8"))
        for node in tree.body:
            if isinstance(node, ast.ClassDef):
                mapping[node.name] = file.stem
    return mapping


def classify(op: Operation) -> tuple[str | None, str | None]:
    """Return (dataset key, kind) for a dataset operation."""
    parts = op.path.strip("/").split("/")
    if parts[0] == "datasets" and len(parts) >= 2:
        key = parts[1]
        sub = parts[2] if len(parts) > 2 else ""
        if sub == "":
            return key, "describe"
        if op.name == f"{sub}_{key}":
            return key, sub
        return key, None
    if parts[0] == "downloads" and len(parts) == 3:
        key = parts[1]
        return key, "download_index" if parts[2] == "index.json" else "download"
    return None, None


def build(operations: list[Operation]) -> tuple[list[Operation], dict[str, Dataset]]:
    general: list[Operation] = []
    datasets: dict[str, Dataset] = {}
    categories = model_categories()
    for op in operations:
        key, kind = classify(op)
        if key is None:
            general.append(op)
            continue
        dataset = datasets.setdefault(key, Dataset(key))
        if kind is None or kind in dataset.operations:
            dataset.others.append(op)
        else:
            dataset.operations[kind] = op
    for dataset in datasets.values():
        for op in [*dataset.operations.values(), *dataset.others]:
            model = op.returns.removeprefix("list[").removesuffix("]").removeprefix("models.")
            if model.startswith("Describe") or model not in categories:
                continue
            category = categories[model]
            if category in CATEGORY_TITLES:
                dataset.category = category
                break
    return general, datasets


def _signature(op: Operation) -> str:
    args = []
    for p in op.params:
        args.append(p.name if p.required else f"{p.name}=…")
    return f"{op.name}({', '.join(args)})"


def _param_table(op: Operation) -> list[str]:
    if not op.params:
        return []
    lines = ["", "| 參數 | 型別 | 必填 |", "|---|---|---|"]
    for p in op.params:
        annotation = p.annotation.replace("|", "\\|")
        lines.append(f"| `{p.name}` | `{annotation}` | {'是' if p.required else ''} |")
    return lines


def _op_line(op: Operation) -> str:
    returns = op.returns.replace("|", "\\|")
    return f"| `{_signature(op)}` | `{op.http_method} {op.path}` | `{returns}` |"


def render(general: list[Operation], datasets: dict[str, Dataset]) -> str:
    total = len(general) + sum(len(d.operations) + len(d.others) for d in datasets.values())
    out: list[str] = [
        "# API 方法參考",
        "",
        "> 此檔由 `python scripts/gen_api_docs.py` 從 `src/tw_dashboard/api.py` 自動產生，請勿手動修改。",
        "",
        f"`Client` 共提供 **{total}** 個 API 方法，涵蓋 **{len(datasets)}** 個資料集。",
        "所有方法都是 `async`，參數一律以關鍵字傳入（例如 `await client.latest_aqi_obs(county=\"臺北市\")`）。",
        "",
        "## 每個方法都有的參數",
        "",
        "| 參數 | 說明 |",
        "|---|---|",
        "| `detailed: bool = False` | 設為 `True` 時回傳 `APIResponse`（含 `status`、`headers`、`raw`、`data`、`meta`），否則只回傳 `data`。 |",
        "| `force: bool = False` | GET 回應預設快取 10 分鐘（`Client(cache_ttl=...)` 可調整）；設為 `True` 時略過快取、重新向伺服器抓取並更新快取。 |",
        "| `if_none_match: str` | 送出 `If-None-Match` 標頭，搭配 ETag 做快取（大部分資料集方法都有）。 |",
        "| `**request_options` | 直接傳給 `aiohttp` 的 `session.request()`，例如 `timeout=aiohttp.ClientTimeout(total=10)`。 |",
        "",
        "## 方法命名規則",
        "",
        "| 方法 | 用途 |",
        "|---|---|",
        "| `describe_<資料集>()` | 資料集說明：欄位、來源、更新頻率 |",
        "| `latest_<資料集>()` | 最新一筆／最新快照 |",
        "| `history_<資料集>(from_=…, to=…, cursor=…)` | 歷史資料，分頁用 `cursor` |",
        "| `sites_<資料集>()` | 測站／地點清單 |",
        "| `download_index_<資料集>()` | 可下載的月份清單 |",
        "| `download_<資料集>(month=\"YYYY-MM\")` | 下載該月份的 `.csv.gz` 原始檔（回傳 `Download`） |",
        "",
        "Python 保留字會加底線：查詢參數 `from` 在方法裡寫成 `from_`。",
        "",
        "## 通用方法",
        "",
        "| 方法 | HTTP | 回傳 |",
        "|---|---|---|",
    ]
    out += [_op_line(op) for op in general]
    for op in general:
        if op.params:
            out += ["", f"**`{op.name}`**", *_param_table(op)]

    grouped: dict[str, list[Dataset]] = defaultdict(list)
    for dataset in datasets.values():
        grouped[dataset.category or ""].append(dataset)
    order = [c for c in CATEGORY_TITLES if c in grouped] + ([""] if "" in grouped else [])

    out += ["", "## 資料集目錄", ""]
    for category in order:
        title = CATEGORY_TITLES.get(category, OTHER_CATEGORY)
        keys = ", ".join(f"[`{d.key}`](#{d.key})" for d in sorted(grouped[category], key=lambda d: d.key))
        out.append(f"- **{title}**：{keys}")

    for category in order:
        title = CATEGORY_TITLES.get(category, OTHER_CATEGORY)
        out += ["", f"## {title}"]
        for dataset in sorted(grouped[category], key=lambda d: d.key):
            ops = [dataset.operations[k] for k in KIND_ORDER if k in dataset.operations] + dataset.others
            out += ["", f"### {dataset.key}", "", "| 方法 | HTTP | 回傳 |", "|---|---|---|"]
            out += [_op_line(op) for op in ops]
            seen: dict[str, str] = {}
            param_rows: list[str] = []
            for op in ops:
                for p in op.params:
                    if p.name in seen:
                        continue
                    seen[p.name] = p.annotation
                    used = [o.name.removesuffix("_" + dataset.key) for o in ops if any(q.name == p.name for q in o.params)]
                    annotation = p.annotation.replace("|", "\\|")
                    param_rows.append(f"| `{p.name}` | `{annotation}` | {', '.join(used)} |")
            if param_rows:
                out += ["", "| 參數 | 型別 | 用在 |", "|---|---|---|", *param_rows]
    return "\n".join(out) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true", help="fail if docs/api-reference.md is out of date")
    args = parser.parse_args()
    general, datasets = build(parse_operations())
    content = render(general, datasets)
    if args.check:
        current = OUTPUT.read_text(encoding="utf-8") if OUTPUT.exists() else ""
        if current != content:
            print(f"{OUTPUT.relative_to(ROOT)} is out of date; run: python scripts/gen_api_docs.py", file=sys.stderr)
            return 1
        print(f"{OUTPUT.relative_to(ROOT)} is up to date")
        return 0
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(content, encoding="utf-8", newline="\n")
    print(f"wrote {OUTPUT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
