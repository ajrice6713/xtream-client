from pydantic import BaseModel, ConfigDict, field_validator


class Episode(BaseModel):
    model_config = ConfigDict(extra="ignore")

    id: str = ""
    episode_num: int = 0
    title: str = ""
    container_extension: str = ""
    info: dict = {}
    custom_sid: str = ""
    added: str = ""
    season: int = 0
    direct_source: str = ""

    @field_validator("episode_num", "season", mode="before")
    @classmethod
    def coerce_int(cls, v: object) -> int:
        try:
            return int(v)  # type: ignore[arg-type]
        except (TypeError, ValueError):
            return 0


class SeriesInfoDetail(BaseModel):
    model_config = ConfigDict(extra="ignore")

    name: str = ""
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

    @field_validator("backdrop_path", mode="before")
    @classmethod
    def coerce_backdrop(cls, v: object) -> list[str]:
        if not v:
            return []
        if isinstance(v, list):
            return [str(i) for i in v]
        return [str(v)]


class SeriesResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")

    # seasons is a dict keyed by season number (as string)
    seasons: dict[str, dict] = {}
    # episodes is a dict keyed by season number → list of episodes
    episodes: dict[str, list[Episode]] = {}
    info: SeriesInfoDetail = SeriesInfoDetail()

    @field_validator("episodes", mode="before")
    @classmethod
    def coerce_episodes(cls, v: object) -> dict[str, list[Episode]]:
        if not v or not isinstance(v, dict):
            return {}
        result: dict[str, list[Episode]] = {}
        for season_num, ep_list in v.items():
            if isinstance(ep_list, list):
                result[str(season_num)] = [Episode.model_validate(e) for e in ep_list]
        return result
