import requests
from requests import Response


class XtreamClient:
    LIVE = "Live"
    VOD = "VOD"
    SERIES = "Series"

    def __init__(self, server: str, username: str, password: str) -> None:
        self.server = server.rstrip("/")
        self.username = username
        self.password = password
        self.auth_data: dict = {}

    def authenticate(self) -> Response:
        r = requests.get(self._url(""))
        self.auth_data = r.json()
        return r

    def categories(self, stream_type: str) -> Response:
        actions: dict[str, str] = {
            self.LIVE: "get_live_categories",
            self.VOD: "get_vod_categories",
            self.SERIES: "get_series_categories",
        }
        return requests.get(self._url(actions[stream_type]), stream=True)

    def streams(self, stream_type: str) -> Response:
        actions: dict[str, str] = {
            self.LIVE: "get_live_streams",
            self.VOD: "get_vod_streams",
            self.SERIES: "get_series",
        }
        return requests.get(self._url(actions[stream_type]), stream=True)

    def streams_by_category(self, stream_type: str, category_id: str) -> Response:
        actions: dict[str, str] = {
            self.LIVE: "get_live_streams",
            self.VOD: "get_vod_streams",
            self.SERIES: "get_series",
        }
        return requests.get(
            self._url(actions[stream_type], category_id=category_id), stream=True
        )

    def vod_info(self, vod_id: int) -> Response:
        return requests.get(self._url("get_vod_info", vod_id=vod_id), stream=True)

    def series_info(self, series_id: int) -> Response:
        return requests.get(
            self._url("get_series_info", series_id=series_id), stream=True
        )

    def live_epg(self, stream_id: int, limit: int | None = None) -> Response:
        if limit is not None:
            return requests.get(
                self._url("get_short_epg", stream_id=stream_id, limit=limit),
                stream=True,
            )
        return requests.get(
            self._url("get_short_epg", stream_id=stream_id), stream=True
        )

    def all_live_epg(self, stream_id: int) -> Response:
        return requests.get(
            self._url("get_simple_data_table", stream_id=stream_id), stream=True
        )

    def all_epg(self) -> Response:
        url = (
            f"{self.server}/xmltv.php?username={self.username}&password={self.password}"
        )
        return requests.get(url, stream=True)

    def _url(self, action: str, **params) -> str:
        base = f"{self.server}/player_api.php?username={self.username}&password={self.password}"
        if action:
            base += f"&action={action}"
        for key, value in params.items():
            base += f"&{key}={value}"
        return base
