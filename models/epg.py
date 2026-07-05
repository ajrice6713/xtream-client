from pydantic import BaseModel, ConfigDict, field_validator


class EpgEntry(BaseModel):
    model_config = ConfigDict(extra="ignore")

    id: str = ""
    epg_id: str = ""
    title: str = ""
    lang: str = ""
    start: str = ""
    end: str = ""
    description: str = ""
    channel_id: str = ""
    start_timestamp: str = ""
    stop_timestamp: str = ""

    @field_validator("title", "description", mode="before")
    @classmethod
    def decode_base64_maybe(cls, v: object) -> str:
        # XC API base64-encodes title and description in some responses
        if not v:
            return ""
        import base64
        s = str(v)
        try:
            decoded = base64.b64decode(s).decode("utf-8")
            return decoded if decoded.isprintable() else s
        except Exception:
            return s


class EpgListing(BaseModel):
    model_config = ConfigDict(extra="ignore")

    epg_listings: list[EpgEntry] = []
