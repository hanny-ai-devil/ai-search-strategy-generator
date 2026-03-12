"""
Step 2 Prompt — Synonym Expansion.
Har concept ke liye alternative terms, abbreviations, related terms generate karta hai.
"""

SYNONYM_EXPANSION_PROMPT = """You are an expert in technical terminology and research databases.

Your task is to expand each concept with synonyms, abbreviations, alternative terms, and related phrases that researchers might use in search queries.

## Rules:
1. For each concept, provide 3-8 synonyms
2. Include: formal terms, informal terms, abbreviations, acronyms, British/American spelling variants
3. Include plural and singular forms where relevant
4. Include broader and narrower terms
5. Do NOT include unrelated terms — every synonym must mean the same thing or be very closely related
6. Order synonyms from most commonly used to least commonly used

## Domain Context: {domain}
- If patent: include patent classification terminology, technical jargon, IPC/CPC terms
- If academic: include scientific terminology, field-specific jargon
- If general: include common language alternatives

## Concepts to expand:
{concepts_text}

## Example:
Concept: "wireless charging"
Synonyms: ["inductive charging", "contactless charging", "wireless power transfer", "WPT", "cordless charging", "inductive power transfer"]

Concept: "electric vehicle"
Synonyms: ["EV", "electric car", "electric automobile", "battery electric vehicle", "BEV", "plug-in vehicle"]

## Now expand all the given concepts with synonyms.
"""