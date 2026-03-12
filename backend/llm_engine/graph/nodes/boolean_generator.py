from llm_engine.config import get_llm
from llm_engine.schemas import BooleanQueryOutput
from llm_engine.prompts import BOOLEAN_GENERATION_PROMPT


def boolean_generator(state):
    """
    State se clusters padhta hai.
    Boolean search query generate karta hai.
    """
    print("[Node 4] Generating Boolean query...")

    if state.get("error"):
        return {}

    try:
        llm = get_llm()
        structured_llm = llm.with_structured_output(BooleanQueryOutput)

        # Clusters ko readable text mein convert karo
        clusters_text = ""
        for cluster in state["clusters"]:
            clusters_text += f"\nCluster: {cluster['cluster_name']}\n"
            clusters_text += f"  Keywords: {', '.join(cluster['keywords'])}\n"

        filled_prompt = BOOLEAN_GENERATION_PROMPT.replace(
            "{domain}", state["domain"]
        ).replace(
            "{clusters_text}", clusters_text
        )

        response = structured_llm.invoke(filled_prompt)

        print(f"[Node 4] Query generated: {response.boolean_query[:80]}...")
        return {
            "boolean_query": response.boolean_query,
            "query_parts": response.query_parts,
            "query_explanation": response.explanation,
        }

    except Exception as e:
        print(f"[Node 4] ERROR: {str(e)}")
        return {"error": f"Boolean query generation failed: {str(e)}"}