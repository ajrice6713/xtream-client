from pydantic import BaseModel, ConfigDict, field_validator, model_validator


def _null_to_empty(data: object) -> object:
    """Convert None values to '' so string fields don't fail validation.
    Field-level validators run after this and can convert back to None where needed."""
    if isinstance(data, dict):
        return {k: ("" if v is None else v) for k, v in data.items()}
    return data


class LiveStream(BaseModel):
    model_config = ConfigDict(extra="ignore")

    @model_validator(mode="before")
    @classmethod
    def _normalize(cls, data: object) -> object:
        return _null_to_empty(data)

    num: int = 0
    name: str = ""
    stream_type: str = "live"
    stream_id: int
    stream_icon: str = ""
    epg_channel_id: str | None = None
    added: str = ""
    is_kids: int = 0
    is_news: int = 0
    is_movie: int = 0
    is_series: int = 0
    tv_archive: int = 0
    tv_archive_duration: str = "0"
    category_id: str = ""
    category_ids: list[int] = []
    thumbnail: str = ""

    @field_validator("category_id", "tv_archive_duration", mode="before")
    @classmethod
    def coerce_to_str(cls, v: object) -> str:
        return str(v) if v is not None else ""

    @field_validator("epg_channel_id", mode="before")
    @classmethod
    def empty_to_none(cls, v: object) -> str | None:
        if not v:
            return None
        return str(v)


class VodStream(BaseModel):
    model_config = ConfigDict(extra="ignore")

    @model_validator(mode="before")
    @classmethod
    def _normalize(cls, data: object) -> object:
        return _null_to_empty(data)

    num: int = 0
    name: str = ""
    stream_type: str = "movie"
    stream_id: int
    stream_icon: str = ""
    rating: str = ""
    rating_5based: float = 0.0
    added: str = ""
    is_adult: int = 0
    category_id: str = ""
    category_ids: list[int] = []
    container_extension: str = ""
    custom_sid: str = ""
    direct_source: str = ""

    @field_validator("category_id", "added", mode="before")
    @classmethod
    def coerce_to_str(cls, v: object) -> str:
        return str(v) if v is not None else ""

    @field_validator("rating_5based", mode="before")
    @classmethod
    def coerce_rating(cls, v: object) -> float:
        try:
            return float(v)  # type: ignore[arg-type]
        except (TypeError, ValueError):
            return 0.0


class SeriesEntry(BaseModel):
    model_config = ConfigDict(extra="ignore")

    @model_validator(mode="before")
    @classmethod
    def _normalize(cls, data: object) -> object:
        return _null_to_empty(data)

    num: int = 0
    name: str = ""
    series_id: int
    cover: str = ""
    plot: str = ""
    cast: str = ""
    director: str = ""
    genre: str = ""
    releaseDate: str = ""
    last_modified: str = ""
    rating: str = ""
    rating_5based: float = 0.0
    backdrop_path: list[str] = []
    youtube_trailer: str = ""
    episode_run_time: str = ""
    category_id: str = ""
    category_ids: list[int] = []

    @field_validator("category_id", "last_modified", mode="before")
    @classmethod
    def coerce_to_str(cls, v: object) -> str:
        return str(v) if v is not None else ""

    @field_validator("rating_5based", mode="before")
    @classmethod
    def coerce_rating(cls, v: object) -> float:
        try:
            return float(v)  # type: ignore[arg-type]
        except (TypeError, ValueError):
            return 0.0

    @field_validator("backdrop_path", mode="before")
    @classmethod
    def coerce_backdrop(cls, v: object) -> list[str]:
        if not v:
            return []
        if isinstance(v, list):
            return [str(i) for i in v]
        return [str(v)]
