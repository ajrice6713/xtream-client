import argparse
import datetime
import json
import os
import sys

from dotenv import load_dotenv

from utils import load_source
from xtream import XtreamClient

load_dotenv()

parser = argparse.ArgumentParser(description="Test an Xtream Codes provider.")
parser.add_argument(
    "prefix",
    nargs="?",
    default="PROVIDER",
    help=".env prefix for provider credentials (default: PROVIDER)",
)
parser.add_argument("--no-live", action="store_true", help="Skip fetching live streams")
parser.add_argument("--no-vod", action="store_true", help="Skip fetching VOD")
parser.add_argument("--no-series", action="store_true", help="Skip fetching series")
parser.add_argument(
    "--no-write", action="store_true", help="Skip writing JSON files to data/"
)
args = parser.parse_args()

provider_name, client = load_source(args.prefix.upper())
write_files = not args.no_write

os.makedirs("data", exist_ok=True)


def write_json(filename: str, data: object) -> None:
    if write_files:
        with open(f"data/{filename}", "w") as fp:
            json.dump(data, fp, indent=2)


def write_md(filename: str, content: str) -> None:
    with open(f"data/{filename}", "w") as fp:
        fp.write(content)


def fmt_rating(rating: str) -> str:
    try:
        return f"{float(rating):.1f}"
    except (ValueError, TypeError):
        return "—"


def fmt_year(added: str) -> str:
    try:
        return str(datetime.datetime.fromtimestamp(int(added)).year)
    except (ValueError, TypeError, OSError):
        return "—"


def sort_name(item: dict) -> str:
    return item.get("name", "")


# --- Authenticate ---
auth = client.authenticate().json()
write_json(f"{provider_name}-auth.json", auth)

user = auth["user_info"]
srv = auth["server_info"]


def fmt_ts(ts: str) -> str:
    try:
        return datetime.datetime.fromtimestamp(float(ts)).strftime("%Y-%m-%d")
    except (ValueError, TypeError, OSError):
        return str(ts)


exp_date = fmt_ts(user["exp_date"])
created_at = fmt_ts(user["created_at"])
server_ts = fmt_ts(str(srv["timestamp_now"]))

if user["status"] != "Active":
    sys.exit(
        f"{provider_name}: account status is {user['status']} "
        f"(expiration {exp_date}). Skipping content fetch."
    )

# --- Fetch content ---

live_cat_count = live_count = 0
vod_cat_count = vod_count = 0
series_cat_count = series_count = 0

live_category_data: list = []
live_stream_data: list = []
vod_category_data: list = []
vod_stream_data: list = []
series_category_data: list = []
series_stream_data: list = []

if not args.no_live:
    live_category_data = client.categories(XtreamClient.LIVE).json()
    write_json(f"{provider_name}-live-categories.json", live_category_data)
    live_stream_data = client.streams(XtreamClient.LIVE).json()
    write_json(f"{provider_name}-live-streams.json", live_stream_data)
    live_cat_count = len(live_category_data)
    live_count = len(live_stream_data)

if not args.no_vod:
    vod_category_data = client.categories(XtreamClient.VOD).json()
    write_json(f"{provider_name}-vod-categories.json", vod_category_data)
    vod_stream_data = client.streams(XtreamClient.VOD).json()
    write_json(f"{provider_name}-vod-streams.json", vod_stream_data)
    vod_cat_count = len(vod_category_data)
    vod_count = len(vod_stream_data)

if not args.no_series:
    series_category_data = client.categories(XtreamClient.SERIES).json()
    write_json(f"{provider_name}-series-categories.json", series_category_data)
    series_stream_data = client.streams(XtreamClient.SERIES).json()
    write_json(f"{provider_name}-series-streams.json", series_stream_data)
    series_cat_count = len(series_category_data)
    series_count = len(series_stream_data)

total_streams = live_count + vod_count + series_count

# --- Terminal summary ---

W = 42
print(f"\n{'─' * W}")
print(f"  {provider_name}")
print(f"  {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print(f"{'─' * W}")
print(f"  {'Status':<18} {user['status']}")
print(f"  {'Username':<18} {user['username']}")
print(f"  {'Expiration':<18} {exp_date}")
print(f"  {'Connections':<18} {user['active_cons']} / {user['max_connections']} max")
print(f"  {'Trial':<18} {'yes' if str(user['is_trial']) == '1' else 'no'}")
print(f"  {'Formats':<18} {', '.join(user['allowed_output_formats'])}")
print(f"{'─' * W}")
print(f"  {'Server':<18} {srv['url']}:{srv['port']}")
print(f"  {'Protocol':<18} {srv['server_protocol']}")
print(f"  {'Timezone':<18} {srv['timezone']}")
print(f"{'─' * W}")
if not args.no_live:
    print(f"  {'Live':<18} {live_count:>7,}  streams  ({live_cat_count} categories)")
if not args.no_vod:
    print(f"  {'VOD':<18} {vod_count:>7,}  streams  ({vod_cat_count} categories)")
if not args.no_series:
    print(
        f"  {'Series':<18} {series_count:>7,}  titles   ({series_cat_count} categories)"
    )
print(f"  {'Total':<18} {total_streams:>7,}")
print(f"{'─' * W}\n")

# --- Write RESULT.md ---

with open(f"data/{provider_name}-RESULT.md", "w") as f:
    f.write(f"# Provider Test: {provider_name}\n")
    f.write(f"_Run: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}_\n\n")

    f.write("## Account\n\n| | |\n|---|---|\n")
    f.write(f"| Username | {user['username']} |\n")
    f.write(f"| Status | {user['status']} |\n")
    f.write(f"| Expiration | {exp_date} |\n")
    f.write(f"| Created | {created_at} |\n")
    f.write(f"| Max Connections | {user['max_connections']} |\n")
    f.write(f"| Active Connections | {user['active_cons']} |\n")
    f.write(f"| Trial | {user['is_trial']} |\n")
    f.write(f"| Output Formats | {', '.join(user['allowed_output_formats'])} |\n\n")

    f.write("## Server\n\n| | |\n|---|---|\n")
    f.write(f"| Address | {srv['url']} |\n")
    f.write(f"| Protocol | {srv['server_protocol']} |\n")
    f.write(f"| Port | {srv['port']} |\n")
    f.write(f"| HTTPS Port | {srv['https_port']} |\n")
    f.write(f"| RTMP Port | {srv['rtmp_port']} |\n")
    f.write(f"| Timezone | {srv['timezone']} |\n")
    f.write(f"| Time | {srv['time_now']} |\n\n")

    f.write("## Content\n\n| Type | Categories | Streams |\n|---|---|---|\n")
    if not args.no_live:
        f.write(f"| Live | {live_cat_count:,} | {live_count:,} |\n")
    if not args.no_vod:
        f.write(f"| VOD | {vod_cat_count:,} | {vod_count:,} |\n")
    if not args.no_series:
        f.write(f"| Series | {series_cat_count:,} | {series_count:,} |\n")
    f.write(f"| **Total** | | **{total_streams:,}** |\n")

# --- Write detail markdown files ---

written: list[str] = [f"{provider_name}-RESULT.md"]

if not args.no_live and live_category_data:
    lines: list[str] = [f"# Live Streams: {provider_name}\n\n"]
    live_category_data.sort(key=sort_name)
    for cat in live_category_data:
        cat_streams = [
            s for s in live_stream_data if s["category_id"] == cat["category_id"]
        ]
        if not cat_streams:
            continue
        lines.append(f"## {cat['category_name']} ({len(cat_streams)} streams)\n\n")
        lines.append(f"| {'Name':<55} | {'ID':>7} | {'EPG Channel':<32} | DVR |\n")
        lines.append(f"|{'-' * 57}|{'-' * 9}|{'-' * 34}|{'-' * 5}|\n")
        for s in cat_streams:
            epg = s.get("epg_channel_id") or "—"
            dvr = "✓" if s.get("tv_archive") else "—"
            lines.append(
                f"| {s['name'][:55]:<55} | {s['stream_id']:>7} | {epg[:32]:<32} | {dvr:<3} |\n"
            )
        lines.append("\n")
    write_md(f"{provider_name}-live.md", "".join(lines))
    written.append(f"{provider_name}-live.md")

if not args.no_vod and vod_category_data:
    lines = [f"# VOD: {provider_name}\n\n"]
    for cat in sorted(vod_category_data, key=sort_name):
        cat_streams = sorted(
            [s for s in vod_stream_data if s["category_id"] == cat["category_id"]],
            key=sort_name,
        )
        if not cat_streams:
            continue
        lines.append(f"## {cat['category_name']} ({len(cat_streams)} titles)\n\n")
        lines.append(f"| {'Name':<60} | {'ID':>7} | Year | Rating | Ext  |\n")
        lines.append(f"|{'-' * 62}|{'-' * 9}|{'-' * 6}|{'-' * 8}|{'-' * 6}|\n")
        for s in cat_streams:
            lines.append(
                f"| {s['name'][:60]:<60} | {s['stream_id']:>7} | {fmt_year(s.get('added')):>4} | {fmt_rating(s.get('rating')):>6} | {s.get('container_extension', '—'):<4} |\n"
            )
        lines.append("\n")
    write_md(f"{provider_name}-vod.md", "".join(lines))
    written.append(f"{provider_name}-vod.md")

if not args.no_series and series_category_data:
    lines = [f"# Series: {provider_name}\n\n"]
    for cat in sorted(series_category_data, key=sort_name):
        cat_streams = sorted(
            [s for s in series_stream_data if s["category_id"] == cat["category_id"]],
            key=sort_name,
        )
        if not cat_streams:
            continue
        lines.append(f"## {cat['category_name']} ({len(cat_streams)} titles)\n\n")
        lines.append(f"| {'Name':<70} | {'ID':>7} |\n")
        lines.append(f"|{'-' * 72}|{'-' * 9}|\n")
        for s in cat_streams:
            lines.append(f"| {s['name'][:70]:<70} | {s['series_id']:>7} |\n")
        lines.append("\n")
    write_md(f"{provider_name}-series.md", "".join(lines))
    written.append(f"{provider_name}-series.md")

print(f"data/ → {', '.join(written)}")
