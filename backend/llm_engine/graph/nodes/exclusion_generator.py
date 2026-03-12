"""
Node 6 — Exclusion Term Generation.
Irrelevant results hatane ke liye NOT terms.
"""

from llm_engine.config import get_llm
from llm_engine.schemas import ExclusionOutput
from llm_engine.prompts import EXCLUSION_GENERATION_PROMPT


def exclusion_generator(state):
    """
    State se problem_description + boolean_query padhta hai.
    NOT terms generate karta hai.
    """
    print("[Node 6] Generating exclusions...")

    if state.get("error"):
        return {}

    try:
        llm = get_llm()
        structured_llm = llm.with_structured_output(ExclusionOutput)

        filled_prompt = EXCLUSION_GENERATION_PROMPT.replace(
            "{domain}", state["domain"]
        ).replace(
            "{problem_description}", state["problem_description"]
        ).replace(
            "{boolean_query}", state["boolean_query"]
        )
        response = structured_llm.invoke(filled_prompt)

        exclusions = [
            {"term": e.term, "reason": e.reason}
            for e in response.exclusions
        ]

        print(f"[Node 6] Generated {len(exclusions)} exclusion terms")
        return {"exclusions": exclusions}

    except Exception as e:
        print(f"[Node 6] ERROR: {str(e)}")
        return {"error": f"Exclusion generation failed: {str(e)}"}