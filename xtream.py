import requests
from requests import Response

from models import (
    AuthResponse,
    Category,
    EpgListing,
    LiveStream,
    SeriesEntry,
    SeriesResponse,
    VodResponse,
    VodStream,
)


class XtreamClient:
    def __init__(self, server: str, username: str, password: str) -> None:
        self.server = server.rstrip("/")
        self.username = username
        self.password = password
        self.auth: AuthResponse | None = None

    def authenticate(self) -> AuthResponse:
        r = requests.get(self._url(""))
        r.raise_for_status()
        self.auth = AuthResponse.model_validate(r.json())
        return self.auth

    # --- Categories ---

    def live_categories(self) -> list[Category]:
        return self._categories("get_live_categories")

    def vod_categories(self) -> list[Category]:
        return self._categories("get_vod_categories")

    def series_categories(self) -> list[Category]:
        return self._categories("get_series_categories")

    def _categories(self, action: str) -> list[Category]:
        r = requests.get(self._url(action))
        r.raise_for_status()
        return [Category.model_validate(c) for c in r.json()]

    # --- Streams ---

    def live_streams(self, category_id: str | None = None) -> list[LiveStream]:
        params = {"category_id": category_id} if category_id else {}
        r = requests.get(self._url("get_live_streams", **params))
        r.raise_for_status()
        return [LiveStream.model_validate(s) for s in r.json()]

    def vod_streams(self, category_id: str | None = None) -> list[VodStream]:
        params = {"category_id": category_id} if category_id else {}
        r = requests.get(self._url("get_vod_streams", **params))
        r.raise_for_status()
        return [VodStream.model_validate(s) for s in r.json()]

    def series(self, category_id: str | None = None) -> list[SeriesEntry]:
        params = {"category_id": category_id} if category_id else {}
        r = requests.get(self._url("get_series", **params))
        r.raise_for_status()
        return [SeriesEntry.model_validate(s) for s in r.json()]

    # --- Detail ---

    def vod_info(self, vod_id: int) -> VodResponse:
        r = requests.get(self._url("get_vod_info", vod_id=vod_id))
        r.raise_for_status()
        return VodResponse.model_validate(r.json())

    def series_info(self, series_id: int) -> SeriesResponse:
        r = requests.get(self._url("get_series_info", series_id=series_id))
        r.raise_for_status()
        return SeriesResponse.model_validate(r.json())

    # --- EPG ---

    def live_epg(self, stream_id: int, limit: int | None = None) -> EpgListing:
        params: dict = {"stream_id": stream_id}
        if limit is not None:
            params["limit"] = limit
        r = requests.get(self._url("get_short_epg", **params))
        r.raise_for_status()
        return EpgListing.model_validate(r.json())

    def all_live_epg(self, stream_id: int) -> EpgListing:
        r = requests.get(self._url("get_simple_data_table", stream_id=stream_id))
        r.raise_for_status()
        return EpgListing.model_validate(r.json())

    def all_epg(self) -> Response:
        url = f"{self.server}/xmltv.php?username={self.username}&password={self.password}"
        return requests.get(url)

    def _url(self, action: str, **params: object) -> str:
        base = f"{self.server}/player_api.php?username={self.username}&password={self.password}"
        if action:
            base += f"&action={action}"
        for key, value in params.items():
            base += f"&{key}={value}"
        return base
