# CLAUDE.md

Python 3 client for the Xtream Codes player API (v2). Forked from chazlarson/py-xtream-codes; rewritten for Python 3, `.env`-based config, and typed Pydantic models.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

## Layout

- **`xtream.py`** — `XtreamClient`. Typed methods returning Pydantic models. No raw `.json()` calls.
- **`models/`** — Pydantic v2 models: `auth.py`, `category.py`, `stream.py`, `epg.py`, `vod.py`, `series.py`, `__init__.py` re-exports all.
- **`examples/`** — `provider_test.py`, `compare_sources.py`, and `utils.py` (shared `load_source` helper). Run from `examples/` or any dir; they add `..` to `sys.path`.
- **`data/`** — git-ignored output directory for JSON and markdown files written by examples.

## Running examples

```bash
python examples/provider_test.py LOCAL
python examples/provider_test.py LOCAL --no-vod --no-write
python examples/compare_sources.py LOCAL PROVIDER
```

## Notes

- Never commit `.env`.
- `all_epg()` returns a raw `requests.Response` (XMLTV XML) — not a Pydantic model.
- XC providers are inconsistent; all model fields have safe defaults and coerce types defensively.
