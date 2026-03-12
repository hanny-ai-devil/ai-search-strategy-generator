# from llm_engine.config import get_llm

# llm = get_llm()
# response = llm.invoke("What is Boolean search? Reply in 2 lines.")
# print(response.content)

# from utils.mongodb import MongoDBClient

# mongo = MongoDBClient()
# mongo.client.admin.command("ping")
# print("MongoDB connected!")

# from llm_engine.schemas import ConceptExtractionOutput

# # Valid data — should work
# test_data = {
#     "concepts": [
#         {"name": "battery", "description": "Energy storage device"},
#         {"name": "charging", "description": "Process of supplying energy"},
#     ],
#     "reasoning": "These are the core technical concepts"
# }

# result = ConceptExtractionOutput(**test_data)
# print(result.concepts[0].name)       # battery
# print(result.concepts[1].name)       # charging
# print(len(result.concepts))          # 2
# print("Schema works!")

# try:
#     bad_data = {"concepts": "not a list", "reasoning": 123}
#     ConceptExtractionOutput(**bad_data)
# except Exception as e:
#     print(f"Correctly rejected: {e}")

# from llm_engine.config import get_llm
# from llm_engine.schemas import ConceptExtractionOutput

# llm = get_llm()

# # LLM ko structured output dene pe force karo
# structured_llm = llm.with_structured_output(ConceptExtractionOutput)

# response = structured_llm.invoke(
#     "Extract core technical concepts from: "
#     "Battery charging system that improves charging efficiency "
#     "using temperature adaptive control"
# )

# print(type(response))  # <class 'ConceptExtractionOutput'>
# print(response.concepts[0].name)
# print(response.concepts[0].description)
# print(response.reasoning)

# for concept in response.concepts:
#     print(f"  - {concept.name}: {concept.description}")

# from llm_engine.config import get_llm
# from llm_engine.schemas import ConceptExtractionOutput
# from llm_engine.prompts import CONCEPT_EXTRACTION_PROMPT
# from langchain_core.prompts import ChatPromptTemplate

# # 1. LLM lao
# llm = get_llm()

# # 2. Schema force karo
# structured_llm = llm.with_structured_output(ConceptExtractionOutput)

# # 3. Prompt template banao
# prompt = ChatPromptTemplate.from_messages([
#     ("system", "You are an expert technical research analyst."),
#     ("human", CONCEPT_EXTRACTION_PROMPT)
# ])

# # 4. Chain banao (prompt → LLM → structured output)
# chain = prompt | structured_llm

# # 5. Run karo!
# result = chain.invoke({
#     "problem_description": "Battery charging system that improves charging efficiency using temperature adaptive control",
#     "domain": "patent",
#     "max_concepts": 5
# })

# # 6. Output dekho
# print("=== EXTRACTED CONCEPTS ===")
# for c in result.concepts:
#     print(f"  - {c.name}: {c.description}")
# print(f"\nReasoning: {result.reasoning}")


# from llm_engine.schemas import SynonymExpansionOutput
# from llm_engine.prompts import SYNONYM_EXPANSION_PROMPT

# structured_llm2 = llm.with_structured_output(SynonymExpansionOutput)

# prompt2 = ChatPromptTemplate.from_messages([
#     ("system", "You are an expert in technical terminology."),
#     ("human", SYNONYM_EXPANSION_PROMPT)
# ])

# chain2 = prompt2 | structured_llm2

# # Pehle step ka output use karo
# concepts_text = "\n".join([f"- {c.name}: {c.description}" for c in result.concepts])

# result2 = chain2.invoke({
#     "concepts_text": concepts_text,
#     "domain": "patent"
# })

# print("=== SYNONYMS ===")
# for sg in result2.synonym_groups:
#     print(f"\n  {sg.concept}:")
#     for s in sg.synonyms:
#         print(f"    → {s}")


from llm_engine.graph.workflow import run_search_strategy_pipeline

result = run_search_strategy_pipeline(
    problem_description="Battery charging system that improves charging efficiency using temperature adaptive control",
    domain="patent",
    max_concepts=4,
)

# Dekho kya aaya
print("\n=== CONCEPTS ===")
for c in result["concepts"]:
    print(f"  - {c['name']}: {c['description']}")

print("\n=== SYNONYMS ===")
for s in result["synonyms"]:
    print(f"  {s['concept']}: {', '.join(s['synonyms'])}")

print("\n=== CLUSTERS ===")
for cl in result["clusters"]:
    print(f"  [{cl['cluster_name']}]: {', '.join(cl['keywords'])}")

print("\n=== BOOLEAN QUERY ===")
print(f"  {result['boolean_query']}")

print("\n=== STRATEGIES ===")
for st in result["strategies"]:
    print(f"\n  [{st['strategy_type'].upper()}]")
    print(f"  Query: {st['query']}")
    print(f"  Description: {st['description']}")

print("\n=== EXCLUSIONS ===")
for ex in result["exclusions"]:
    print(f"  NOT {ex}")