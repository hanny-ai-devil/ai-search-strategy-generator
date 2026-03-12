from pydantic import BaseModel, Field
from typing import List


class BooleanQueryOutput(BaseModel):
    boolean_query: str = Field(
        description="Complete Boolean search query using AND, OR, NOT operators"
    )
    query_parts: List[str] = Field(
        description="Individual parts of the query, one per cluster, e.g. '(battery OR cell OR electrochemical cell)'"
    )
    explanation: str = Field(
        description="How the Boolean query was constructed from the clusters"
    )