# xtream-client

Python 3 client for the [Xtream Codes player API](https://forum.xtream-codes.com/topic/3511-how-to-player-api-v2/). Returns typed [Pydantic](https://docs.pydantic.dev/) models instead of raw JSON.

Forked from [chazlarson/py-xtream-codes](https://github.com/chazlarson/py-xtream-codes).

---

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

cp .env.example .env
# edit .env with your credentials
```

---

## Usage

```python
from xtream import XtreamClient

client = XtreamClient(
    server="http://your-provider.example.com",
    username="user",
    password="pass",
)

auth = client.authenticate()
print(auth.user_info.status)       # "Active"
print(auth.server_info.timezone)   # "UTC"

categories = client.live_categories()   # list[Category]
streams = client.live_streams()         # list[LiveStream]

# Filter by category
news = client.live_streams(category_id="42")

vod = client.vod_streams()             # list[VodStream]
series = client.series()               # list[SeriesEntry]

detail = client.vod_info(stream_id)    # VodResponse
info = client.series_info(series_id)   # SeriesResponse

epg = client.live_epg(stream_id)               # EpgListing
epg24 = client.live_epg(stream_id, limit=24)   # EpgListing
xmltv = client.all_epg()                        # requests.Response (XMLTV XML)
```

All models are defined in `models/` and importable from `models`:

```python
from models import AuthResponse, Category, LiveStream, VodStream, SeriesEntry
from models import VodResponse, SeriesResponse, EpgListing, EpgEntry
```

Stream URL format (constructed manually — not returned by the API):

```
Live:   http(s)://domain:port/live/username/password/{stream_id}.{ext}
VOD:    http(s)://domain:port/movie/username/password/{stream_id}.{ext}
Series: http(s)://domain:port/series/username/password/{stream_id}.{ext}
```

---

## Examples

Two scripts in `examples/` show real usage. Both read credentials from `.env` using a named prefix.

### `examples/provider_test.py`

Connects to a provider, prints a compact terminal summary, and writes detailed stream listings to `data/`.

```bash
cd examples
python provider_test.py <PREFIX> [options]
python provider_test.py              # defaults to PROVIDER prefix
```

| Flag | Description |
|---|---|
| `--no-live` | Skip fetching live streams |
| `--no-vod` | Skip fetching VOD |
| `--no-series` | Skip fetching series |
| `--no-write` | Skip writing JSON files |

Writes to `data/` (prefixed with provider name): `{name}-RESULT.md`, `{name}-live.md`, `{name}-vod.md`, `{name}-series.md`, and raw JSON files per content type.

### `examples/compare_sources.py`

Compares live channel lists between two providers.

```bash
cd examples
python compare_sources.py <PREFIX1> <PREFIX2>
```

Prints a compact terminal summary. Full channel overlap and duplicate lists go to `data/{name1}-vs-{name2}-RESULT.md`.

---

## Configuration

Credentials live in `.env` using named prefixes:

```env
PROVIDER_SERVER=http://your-provider.example.com
PROVIDER_USERNAME=your_username
PROVIDER_PASSWORD=your_password
PROVIDER_NAME=My Provider       # optional display label

LOCAL_SERVER=http://local-server.example.com
LOCAL_USERNAME=your_username
LOCAL_PASSWORD=your_password
```

See `.env.example` for a full template. Never commit `.env`.
