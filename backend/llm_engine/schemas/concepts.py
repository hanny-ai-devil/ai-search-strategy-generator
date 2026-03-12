from pydantic import BaseModel, Field
from typing import List

class Concept(BaseModel):
    """Ek single concept."""
    name: str = Field(description="Short concept name, e.g. 'battery charging'")
    description: str = Field(description="One line explanation of this concept")


class ConceptExtractionOutput(BaseModel):
    """Step 1 ka complete output."""
    concepts: List[Concept] = Field(
        description="List of 3-6 core technical concepts extracted from input"
    )
    reasoning: str = Field(
        description="Brief explanation of why these concepts were chosen"
    )