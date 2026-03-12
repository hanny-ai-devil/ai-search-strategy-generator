from pydantic import BaseModel, Field
from typing import List


class ExclusionTerm(BaseModel):
    term: str = Field(description="Term to exclude using NOT operator")
    reason: str = Field(description="Why this term should be excluded")


class ExclusionOutput(BaseModel):
    exclusions: List[ExclusionTerm] = Field(
        description="3-8 terms to exclude from search results"
    )