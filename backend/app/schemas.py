from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field, field_validator


class RecipeBase(BaseModel):
    bean_name: str = Field(min_length=1)
    dose_g: float = Field(gt=0)
    grind_size: str | None = None
    memo: str | None = Field(default=None, max_length=1000)


class RecipeCreate(RecipeBase):
    pass


class RecipeUpdate(BaseModel):
    bean_name: str | None = Field(default=None, min_length=1)
    dose_g: float | None = Field(default=None, gt=0)
    grind_size: str | None = None
    memo: str | None = Field(default=None, max_length=1000)

    @field_validator("bean_name", "dose_g", mode="before")
    @classmethod
    def reject_null_for_non_nullable_fields(cls, value: object) -> object:
        if value is None:
            msg = "Field cannot be null."
            raise ValueError(msg)
        return value


class RecipePublic(RecipeBase):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    created_at: datetime

    @field_validator("created_at")
    @classmethod
    def require_timezone_aware_created_at(cls, value: datetime) -> datetime:
        if value.tzinfo is None or value.utcoffset() is None:
            msg = "created_at must be timezone-aware."
            raise ValueError(msg)
        return value


class RecipesPublic(BaseModel):
    data: list[RecipePublic]
    count: int = Field(ge=0)
