"""
Step 6 Prompt — Exclusion Terms.
Search results se irrelevant cheezein hatane ke liye NOT terms.
"""

EXCLUSION_GENERATION_PROMPT = """You are a search precision expert who identifies irrelevant terms that should be excluded from search results.

Your task is to identify terms that should be EXCLUDED (using NOT operator) to improve search result quality.

## Rules:
1. Suggest 3-8 exclusion terms
2. Each term should be something that shares keywords with the search topic but is actually a DIFFERENT topic
3. Provide a clear reason for each exclusion
4. Focus on terms that would cause false positives in search results
5. Do NOT exclude terms that might be relevant — when in doubt, don't exclude
6. Consider: related but different technologies, homonyms, different application domains

## Input Data:
Original problem: {problem_description}
Core concepts: {concepts_text}
Domain: {domain}

## Example:
Problem: "Battery charging system with temperature control"
Exclusions:
- "solar battery" — different technology domain, not rechargeable battery charging
- "capacitor charging" — different energy storage component
- "fuel cell" — different power source technology
- "battery recycling" — related to batteries but not charging

## Now identify exclusion terms for the given problem.
"""