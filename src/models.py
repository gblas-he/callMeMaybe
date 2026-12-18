from typing import Any
from pydantic import BaseModel, ConfigDict, Field


class ParameterSchema(BaseModel):
    """Schema describing a single function parameter or return value."""
    model_config = ConfigDict(extra="allow")
    type: str = Field(min_length=1)
    description: str | None = None
    enum: list[Any] | None = None