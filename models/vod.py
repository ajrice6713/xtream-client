from pydantic import BaseModel, ConfigDict, field_validator


class VodInfo(BaseModel):
    model_config = ConfigDict(extra="ignore")

    kinopoisk_url: str = ""
    tmdb_id: str = ""
    name: str = ""
    o_name: str = ""
    cover_big: str = ""
    movie_image: str = ""
    releasedate: str = ""
    episode_run_time: str = ""
    youtube_trailer: str = ""
    director: str = ""
    actors: str = ""
    cast: str = ""
    description: str = ""
    plot: str = ""
    age: str = ""
    mpaa_rating: str = ""
    country: str = ""
    genre: str = ""
    backdrop_path: list[str] = []
    duration_secs: int = 0
    duration: str = ""
    bitrate: int = 0
    rating: str = ""
    subtitles: list[str] = []

    @field_validator("backdrop_path", "subtitles", mode="before")
    @classmethod
    def coerce_list(cls, v: object) -> list:
        if not v:
            return []
        if isinstance(v, list):
            return v
        return [v]


class VodMovieData(BaseModel):
    model_config = ConfigDict(extra="ignore")

    stream_id: int = 0
    name: str = ""
    added: str = ""
    category_id: str = ""
    container_extension: str = ""
    custom_sid: str = ""
    direct_source: str = ""

    @field_validator("category_id", mode="before")
    @classmethod
    def coerce_category_id(cls, v: object) -> str:
        return str(v) if v is not None else ""


class VodResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")

    info: VodInfo
    movie_data: VodMovieData
