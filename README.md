# xtream-client

Python 3 client for the [Xtream Codes player API](https://forum.xtream-codes.com/topic/3511-how-to-player-api-v2/). Includes scripts to inspect provider accounts and compare channel lists across sources.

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

## Configuration

All credentials live in `.env`. Each provider is a named prefix — define as many as you need.

```env
PROVIDER_SERVER=http://your-provider.example.com
PROVIDER_USERNAME=your_username
PROVIDER_PASSWORD=your_password
PROVIDER_NAME=My Provider       # optional display label, defaults to prefix

LOCAL_SERVER=http://local-server.example.com
LOCAL_USERNAME=your_username
LOCAL_PASSWORD=your_password
```

Each prefix must have `_SERVER`, `_USERNAME`, and `_PASSWORD`. `_NAME` is optional and used as a display label.

See `.env.example` for a full template.

---

## Scripts

### `provider_test.py`

Connects to a provider, prints a compact summary to the terminal, and writes detailed stream listings to `data/`.

```bash
python provider_test.py <PREFIX> [options]
python provider_test.py              # defaults to PROVIDER prefix
```

**Options**

| Flag | Description |
|---|---|
| `--no-live` | Skip fetching live streams |
| `--no-vod` | Skip fetching VOD |
| `--no-series` | Skip fetching series |
| `--no-write` | Skip writing JSON files (markdown files still written) |

**Output**

Terminal shows a single-screen summary: account status, server info, and stream counts by type.

The following files are written to `data/`, prefixed with the provider name:

| File | Contents |
|---|---|
| `{name}-RESULT.md` | Account, server, and content count summary |
| `{name}-live.md` | Live streams grouped by category, with EPG channel ID and DVR flag |
| `{name}-vod.md` | VOD titles grouped by category, with year and rating |
| `{name}-series.md` | Series titles grouped by category |
| `{name}-*.json` | Raw API responses for each content type |

---

### `compare_sources.py`

Connects to two named sources and compares their live channel lists.

```bash
python compare_sources.py <PREFIX1> <PREFIX2>
```

**Output**

Terminal shows a single-screen summary: channel counts, unique vs duplicate breakdown, and overlap between the two sources.

Full channel lists (channels only in each source, top duplicates) are written to `data/{name1}-vs-{name2}-RESULT.md`.

---

## API module

`xtream.py` exports `XtreamClient`. Instantiate it with credentials:

```python
from xtream import XtreamClient

client = XtreamClient(
    server="http://your-provider.example.com",
    username="user",
    password="pass",
)

client.authenticate()

categories = client.categories(XtreamClient.LIVE).json()
streams = client.streams(XtreamClient.LIVE).json()
streams_by_cat = client.streams_by_category(XtreamClient.LIVE, category_id).json()

vod_info = client.vod_info(stream_id).json()
series_info = client.series_info(series_id).json()

epg = client.live_epg(stream_id).json()
epg_limited = client.live_epg(stream_id, limit=24).json()
full_epg = client.all_epg().json()
```

Stream types: `XtreamClient.LIVE`, `XtreamClient.VOD`, `XtreamClient.SERIES`

Stream URL formats (built manually — not returned by the API):

```
Live:   http(s)://domain:port/live/username/password/{stream_id}.{ext}
VOD:    http(s)://domain:port/movie/username/password/{stream_id}.{ext}
Series: http(s)://domain:port/series/username/password/{stream_id}.{ext}
```
