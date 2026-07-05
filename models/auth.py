from pydantic import BaseModel, ConfigDict, field_validator


class UserInfo(BaseModel):
    model_config = ConfigDict(extra="ignore")

    username: str = ""
    password: str = ""
    message: str = ""
    auth: int = 0
    status: str = ""
    exp_date: str | None = None
    is_trial: str = "0"
    active_cons: str = "0"
    created_at: str | None = None
    max_connections: str = "1"
    allowed_output_formats: list[str] = []

    @field_validator("exp_date", "created_at", mode="before")
    @classmethod
    def coerce_to_str(cls, v: object) -> str | None:
        if v is None:
            return None
        return str(v)


class ServerInfo(BaseModel):
    model_config = ConfigDict(extra="ignore")

    url: str = ""
    port: str = ""
    https_port: str = ""
    server_protocol: str = "http"
    rtmp_port: str = ""
    timezone: str = ""
    timestamp_now: int = 0
    time_now: str = ""

    @field_validator("port", "https_port", "rtmp_port", mode="before")
    @classmethod
    def coerce_port(cls, v: object) -> str:
        return str(v) if v is not None else ""


class AuthResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")

    user_info: UserInfo
    server_info: ServerInfo
