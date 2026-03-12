from datetime import datetime, timezone

from langgraph.graph import StateGraph, START, END

from .state import SearchStrategyState
from .nodes import (
    concept_extractor,
    synonym_expander,
    keyword_clusterer,
    boolean_generator,
    strategy_builder,
    exclusion_generator,
)


def build_graph():
    
    # Step 1: Graph banao with state definition
    graph = StateGraph(SearchStrategyState)

    # Step 2: Saare nodes add karo
    graph.add_node("concept_extractor", concept_extractor)
    graph.add_node("synonym_expander", synonym_expander)
    graph.add_node("keyword_clusterer", keyword_clusterer)
    graph.add_node("boolean_generator", boolean_generator)
    graph.add_node("strategy_builder", strategy_builder)
    graph.add_node("exclusion_generator", exclusion_generator)

    # Step 3: Edges add karo (flow define karo)
    graph.add_edge(START, "concept_extractor")
    graph.add_edge("concept_extractor", "synonym_expander")
    graph.add_edge("synonym_expander", "keyword_clusterer")
    graph.add_edge("keyword_clusterer", "boolean_generator")
    graph.add_edge("boolean_generator", "strategy_builder")
    graph.add_edge("strategy_builder", "exclusion_generator")
    graph.add_edge("exclusion_generator", END)

    # Step 4: Compile karo
    return graph.compile()


# Graph ek baar compile karo (reuse hota hai)
compiled_graph = build_graph()


def run_search_strategy_pipeline(
    problem_description,
    domain="patent",
    max_concepts=5,
):
    """
    Poora pipeline run karta hai.
    Views.py isi function ko call karta hai.
    """
    print("=" * 60)
    print("STARTING SEARCH STRATEGY PIPELINE")
    print(f"Input: {problem_description[:80]}...")
    print(f"Domain: {domain}")
    print("=" * 60)

    # Initial state banao (sirf input fields filled hain)
    initial_state = {
        "problem_description": problem_description,
        "domain": domain,
        "max_concepts": max_concepts,
        "concepts": None,
        "concept_reasoning": None,
        "synonyms": None,
        "synonym_reasoning": None,
        "clusters": None,
        "boolean_query": None,
        "query_parts": None,
        "query_explanation": None,
        "strategies": None,
        "exclusions": None,
        "error": None,
    }

    # Graph run karo
    final_state = compiled_graph.invoke(initial_state)

    # Check for errors
    if final_state.get("error"):
        raise Exception(final_state["error"])

    print("=" * 60)
    print("PIPELINE COMPLETE!")
    print("=" * 60)

    # Format output for API response
    result = {
        "problem_description": problem_description,
        "domain": domain,
        "generated_at": datetime.now(timezone.utc),
        "concepts": final_state.get("concepts", []),
        "synonyms": final_state.get("synonyms", []),
        "clusters": final_state.get("clusters", []),
        "boolean_query": final_state.get("boolean_query", ""),
        "strategies": final_state.get("strategies", []),
        "exclusions": [
            e["term"] for e in (final_state.get("exclusions") or [])
        ],
        "explanations": {
            "concept_reasoning": final_state.get("concept_reasoning", ""),
            "synonym_reasoning": final_state.get("synonym_reasoning", ""),
            "query_explanation": final_state.get("query_explanation", ""),
            "exclusion_details": final_state.get("exclusions", []),
        },
    }

    return result