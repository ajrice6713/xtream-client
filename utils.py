import os
import sys
from xtream import XtreamClient


def load_source(prefix: str) -> tuple[str, XtreamClient]:
    server = os.getenv(f"{prefix}_SERVER", "")
    username = os.getenv(f"{prefix}_USERNAME", "")
    password = os.getenv(f"{prefix}_PASSWORD", "")
    name = os.getenv(f"{prefix}_NAME", prefix.lower())

    if not server or not username or not password:
        print(f"Error: missing env vars for prefix '{prefix}' (need {prefix}_SERVER, {prefix}_USERNAME, {prefix}_PASSWORD)")
        sys.exit(1)

    return name, XtreamClient(server, username, password)
