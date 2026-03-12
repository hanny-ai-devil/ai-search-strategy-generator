from pydantic import BaseModel, Field
from typing import List


class KeywordCluster(BaseModel):
    """Ek cluster of related keywords."""
    cluster_name: str = Field(description="Short descriptive name for this cluster")
    keywords: List[str] = Field(
        description="All keywords in this cluster (concept + its synonyms)"
    )


class KeywordClusterOutput(BaseModel):
    """Step 3 ka complete output."""
    clusters: List[KeywordCluster] = Field(
        description="3-6 keyword clusters, one per core concept"
    )