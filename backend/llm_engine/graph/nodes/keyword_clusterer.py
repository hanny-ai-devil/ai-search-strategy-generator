from llm_engine.config import get_llm
from llm_engine.schemas import KeywordClusterOutput
from llm_engine.prompts import KEYWORD_CLUSTERING_PROMPT


def keyword_clusterer(state):
    """
    State se concepts + synonyms padhta hai.
    Unhe organized clusters mein group karta hai.
    """
    print("[Node 3] Clustering keywords...")

    if state.get("error"):
        return {}

    try:
        llm = get_llm()
        structured_llm = llm.with_structured_output(KeywordClusterOutput)

        # Synonyms ko readable text mein convert karo
        synonyms_text = ""
        for group in state["synonyms"]:
            synonyms_text += f"\nConcept: {group['concept']}\n"
            synonyms_text += f"  Synonyms: {', '.join(group['synonyms'])}\n"

        filled_prompt = KEYWORD_CLUSTERING_PROMPT.replace(
            "{synonyms_text}", synonyms_text
        )

        response = structured_llm.invoke(filled_prompt)

        clusters = [
            {"cluster_name": c.cluster_name, "keywords": c.keywords}
            for c in response.clusters
        ]

        print(f"[Node 3] Created {len(clusters)} clusters")
        return {"clusters": clusters}

    except Exception as e:
        print(f"[Node 3] ERROR: {str(e)}")
        return {"error": f"Keyword clustering failed: {str(e)}"}