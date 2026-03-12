"""
Node 1 — Concept Extraction.
User ki description se core technical concepts nikalta hai.
"""

from llm_engine.config import get_llm
from llm_engine.schemas import ConceptExtractionOutput
from llm_engine.prompts import CONCEPT_EXTRACTION_PROMPT


def concept_extractor(state):
    print("[Node 1] Extracting concepts...")

    try:
        llm = get_llm()
        structured_llm = llm.with_structured_output(ConceptExtractionOutput)

        # Prompt fill karo
        filled_prompt = CONCEPT_EXTRACTION_PROMPT.replace(
            "{domain}", state["domain"]
        ).replace(
            "{max_concepts}", str(state["max_concepts"])
        ).replace(
            "{problem_description}", state["problem_description"]
        )

        # LLM call
        response = structured_llm.invoke(filled_prompt)

        # State update karo
        concepts = [
            {"name": c.name, "description": c.description}
            for c in response.concepts
        ]

        print(f"[Node 1] Extracted {len(concepts)} concepts")
        return {
            "concepts": concepts,
            "concept_reasoning": response.reasoning,
        }

    except Exception as e:
        print(f"[Node 1] ERROR: {str(e)}")
        return {"error": f"Concept extraction failed: {str(e)}"}