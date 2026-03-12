from llm_engine.config import get_llm
from llm_engine.schemas import StrategyBuildOutput
from llm_engine.prompts import STRATEGY_BUILDING_PROMPT


def strategy_builder(state):
    """
    State se boolean_query + clusters padhta hai.
    3 alag strategies banata hai.
    """
    print("[Node 5] Building strategies...")

    if state.get("error"):
        return {}

    try:
        llm = get_llm()
        structured_llm = llm.with_structured_output(StrategyBuildOutput)

        clusters_text = ""
        for cluster in state["clusters"]:
            clusters_text += f"\nCluster: {cluster['cluster_name']}\n"
            clusters_text += f"  Keywords: {', '.join(cluster['keywords'])}\n"

        filled_prompt = STRATEGY_BUILDING_PROMPT.replace(
            "{domain}", state["domain"]
        ).replace(
            "{boolean_query}", state["boolean_query"]
        ).replace(
            "{clusters_text}", clusters_text
        )

        response = structured_llm.invoke(filled_prompt)

        strategies = [
            {
                "strategy_type": s.strategy_type,
                "query": s.query,
                "description": s.description,
                "expected_results": s.expected_results,
            }
            for s in response.strategies
        ]

        print(f"[Node 5] Built {len(strategies)} strategies")
        return {"strategies": strategies}

    except Exception as e:
        print(f"[Node 5] ERROR: {str(e)}")
        return {"error": f"Strategy building failed: {str(e)}"}