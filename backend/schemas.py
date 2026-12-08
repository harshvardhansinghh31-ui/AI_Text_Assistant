from typing import Literal

from pydantic import BaseModel,Field,field_validator

from backend.config import settings

class TextRequest(BaseModel):
    text:str = Field(
        min_length=1,
        max_length=settings.MAX_INPUT_CHARS,
    )
    task: Literal["summarize", "explain", "rewrite"]

    @field_validator("text")
    @classmethod
    def reject_blank_text(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("Text cannot be empty.")
        return value.strip()

class TextResponse(BaseModel):
    answer:str
    status: Literal["success", "blocked"]
    message:str