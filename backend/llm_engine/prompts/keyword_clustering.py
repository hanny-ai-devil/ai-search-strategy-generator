"""
Step 3 Prompt — Keyword Clustering.
Concepts + synonyms ko organized clusters mein group karta hai.
"""

KEYWORD_CLUSTERING_PROMPT = """You are a search strategy expert who organizes keywords into logical clusters for Boolean search queries.

Your task is to take the extracted concepts and their synonyms, and organize them into clean keyword clusters.

## Rules:
1. Create one cluster per core concept
2. Each cluster contains: the original concept + all its synonyms
3. Remove any duplicate terms across clusters
4. Give each cluster a short descriptive name (2-4 words)
5. Within each cluster, order terms from most specific to most general
6. Ensure no keyword appears in more than one cluster
7. Remove any low-quality or too-generic terms

## Input Data:
Concepts and their synonyms:
{synonyms_text}

## Example Output:
Cluster "Wireless Charging Method":
- wireless charging
- inductive charging
- contactless charging
- wireless power transfer
- WPT

Cluster "Vehicle Type":
- electric vehicle
- EV
- electric automobile
- battery electric vehicle

## Now organize the given concepts and synonyms into clean clusters.
"""