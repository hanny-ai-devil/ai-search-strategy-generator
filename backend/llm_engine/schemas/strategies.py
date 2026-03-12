from pydantic import BaseModel, Field
from typing import List


class SearchStrategy(BaseModel):
    strategy_type: str = Field(description="One of: broad, balanced, narrow")
    query: str = Field(description="The Boolean search query for this strategy")
    description: str = Field(
        description="What this strategy does, when to use it"
    )
    expected_results: str = Field(
        description="Expected result quality: more results with noise OR fewer precise results"
    )


class StrategyBuildOutput(BaseModel):
    strategies: List[SearchStrategy] = Field(
        description="Exactly 3 strategies: broad, balanced, narrow"
    )