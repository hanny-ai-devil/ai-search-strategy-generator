from pydantic import BaseModel, Field
from typing import List


class SynonymGroup(BaseModel):
    """Ek concept ke saare synonyms."""
    concept: str = Field(description="Original concept name")
    synonyms: List[str] = Field(
        description="List of 3-8 synonyms, abbreviations, and alternative terms"
    )


class SynonymExpansionOutput(BaseModel):
    """Step 2 ka complete output."""
    synonym_groups: List[SynonymGroup] = Field(
        description="Synonyms for each concept"
    )
    reasoning: str = Field(
        description="Brief explanation of synonym selection logic"
    )