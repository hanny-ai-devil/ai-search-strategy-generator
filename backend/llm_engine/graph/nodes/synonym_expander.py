from llm_engine.config import get_llm
from llm_engine.schemas import SynonymExpansionOutput
from llm_engine.prompts import SYNONYM_EXPANSION_PROMPT


def synonym_expander(state):
    print("[Node 2] Expanding synonyms...")

    # Agar pichle step mein error aaya toh skip karo
    if state.get("error"):
        return {}

    try:
        llm = get_llm()
        structured_llm = llm.with_structured_output(SynonymExpansionOutput)

        # Concepts ko text format mein convert karo
        concepts_text = "\n".join(
            [f"- {c['name']}: {c['description']}" for c in state["concepts"]]
        )

        filled_prompt = SYNONYM_EXPANSION_PROMPT.replace(
            "{domain}", state["domain"]
        ).replace(
            "{concepts_text}", concepts_text
        )

        response = structured_llm.invoke(filled_prompt)

        synonyms = [
            {"concept": g.concept, "synonyms": g.synonyms}
            for g in response.synonym_groups
        ]

        print(f"[Node 2] Generated synonyms for {len(synonyms)} concepts")
        return {
            "synonyms": synonyms,
            "synonym_reasoning": response.reasoning,
        }

    except Exception as e:
        print(f"[Node 2] ERROR: {str(e)}")
        return {"error": f"Synonym expansion failed: {str(e)}"}