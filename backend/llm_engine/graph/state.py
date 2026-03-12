from typing import TypedDict, List, Optional


class SearchStrategyState(TypedDict):
    """
    Complete state for the search strategy pipeline.
    Har field ek step ka output hai.
    """
    # Input (user se aata hai)
    problem_description: str
    domain: str
    max_concepts: int

    # Step 1 output
    concepts: Optional[List[dict]]
    concept_reasoning: Optional[str]

    # Step 2 output
    synonyms: Optional[List[dict]]
    synonym_reasoning: Optional[str]

    # Step 3 output
    clusters: Optional[List[dict]]

    # Step 4 output
    boolean_query: Optional[str]
    query_parts: Optional[List[str]]
    query_explanation: Optional[str]

    # Step 5 output
    strategies: Optional[List[dict]]

    # Step 6 output
    exclusions: Optional[List[dict]]

    # Error tracking
    error: Optional[str]