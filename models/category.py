from pydantic import BaseModel, ConfigDict, field_validator


class Category(BaseModel):
    model_config = ConfigDict(extra="ignore")

    category_id: str
    category_name: str
    parent_id: int = 0

    @field_validator("category_id", mode="before")
    @classmethod
    def coerce_id(cls, v: object) -> str:
        return str(v)
