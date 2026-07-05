# CLAUDE.md

Python client for the Xtream Codes player API (v2). Forked from chazlarson/py-xtream-codes; updated for Python 3 and `.env`-based configuration.

## Setup

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# edit .env with your provider credentials
```

## Files

- **`xtream.py`** — exports `XtreamClient`. Instantiate with `server`, `username`, `password`. Stream type constants live on the class: `XtreamClient.LIVE`, `XtreamClient.VOD`, `XtreamClient.SERIES`.
- **`provider_test.py`** — connects to a named provider and prints account info, category counts, and stream listings.
- **`compare_sources.py`** — connects to two named sources and reports duplicate and unique channel names between them.

## Running

```bash
python provider_test.py LOCAL                    # test a provider by .env prefix
python provider_test.py LOCAL --no-vod --no-write  # skip VOD and JSON output
python compare_sources.py LOCAL PROVIDER         # compare two providers
```

## Config reference

See `.env.example` for all available variables. Never commit `.env`.
