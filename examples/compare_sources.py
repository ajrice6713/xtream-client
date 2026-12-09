import argparse
import datetime
import os
import sys
from collections import Counter

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from dotenv import load_dotenv
from utils import load_source

load_dotenv(os.path.join(os.path.dirname(__file__), "..", ".env"))

parser = argparse.ArgumentParser(description="Compare live channel lists between two Xtream Codes sources.")
parser.add_argument("prefix1", help=".env prefix for source 1")
parser.add_argument("prefix2", help=".env prefix for source 2")
args = parser.parse_args()

name1, client1 = load_source(args.prefix1.upper())
name2, client2 = load_source(args.prefix2.upper())

client1.authenticate()
streams1 = client1.live_streams()

client2.authenticate()
streams2 = client2.live_streams()

names1 = [s.name for s in streams1]
names2 = [s.name for s in streams2]
unique_names1 = set(names1)
unique_names2 = set(names2)
duplicates1 = len(names1) - len(unique_names1)
duplicates2 = len(names2) - len(unique_names2)
common_names = unique_names1 & unique_names2
only_in_1 = unique_names1 - unique_names2
only_in_2 = unique_names2 - unique_names1

# --- Terminal summary ---

W = 52
label_w = max(len(name1), len(name2)) + 2

print(f"\n{'─' * W}")
print(f"  {name1} vs {name2}")
print(f"  {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print(f"{'─' * W}")
print(f"  {'Source':<{label_w}}  {'Total':>7}  {'Unique':>7}  {'Dupes':>6}")
print(f"  {name1:<{label_w}}  {len(streams1):>7,}  {len(unique_names1):>7,}  {duplicates1:>6,}")
print(f"  {name2:<{label_w}}  {len(streams2):>7,}  {len(unique_names2):>7,}  {duplicates2:>6,}")
print(f"{'─' * W}")
print(f"  {'Common channels':<{label_w+2}}  {len(common_names):>7,}")
print(f"  {'Only in ' + name1:<{label_w+2}}  {len(only_in_1):>7,}")
print(f"  {'Only in ' + name2:<{label_w+2}}  {len(only_in_2):>7,}")
print(f"{'─' * W}\n")

# --- Write RESULT.md ---

data_dir = os.path.join(os.path.dirname(__file__), "..", "data")
os.makedirs(data_dir, exist_ok=True)
result_file = os.path.join(data_dir, f"{name1}-vs-{name2}-RESULT.md")

with open(result_file, "w") as f:
    f.write(f"# Comparison: {name1} vs {name2}\n")
    f.write(f"_Run: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}_\n\n")

    f.write("## Channel Counts\n\n")
    f.write("| Source | Total | Unique | Duplicates |\n|---|---|---|---|\n")
    f.write(f"| {name1} | {len(streams1):,} | {len(unique_names1):,} | {duplicates1:,} |\n")
    f.write(f"| {name2} | {len(streams2):,} | {len(unique_names2):,} | {duplicates2:,} |\n\n")

    f.write("## Overlap\n\n")
    f.write("| | Count |\n|---|---|\n")
    f.write(f"| Common channels | {len(common_names):,} |\n")
    f.write(f"| Only in {name1} | {len(only_in_1):,} |\n")
    f.write(f"| Only in {name2} | {len(only_in_2):,} |\n\n")

    if duplicates1 > 0:
        f.write(f"## Top Duplicates in {name1}\n\n")
        f.write("| Channel | Count |\n|---|---|\n")
        for name, count in Counter(names1).most_common(20):
            if count > 1:
                f.write(f"| {name} | {count} |\n")
        f.write("\n")

    if duplicates2 > 0:
        f.write(f"## Top Duplicates in {name2}\n\n")
        f.write("| Channel | Count |\n|---|---|\n")
        for name, count in Counter(names2).most_common(20):
            if count > 1:
                f.write(f"| {name} | {count} |\n")

    if only_in_1:
        f.write(f"## Only in {name1} ({len(only_in_1):,} channels)\n\n")
        for name in sorted(only_in_1):
            f.write(f"- {name}\n")
        f.write("\n")

    if only_in_2:
        f.write(f"## Only in {name2} ({len(only_in_2):,} channels)\n\n")
        for name in sorted(only_in_2):
            f.write(f"- {name}\n")

print(f"data/ → {os.path.basename(result_file)}")
