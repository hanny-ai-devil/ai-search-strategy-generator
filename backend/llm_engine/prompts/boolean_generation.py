"""
Step 4 Prompt — Boolean Query Generation.
Clusters se proper Boolean search query banata hai.
"""

BOOLEAN_GENERATION_PROMPT = """You are a Boolean search query expert with deep experience in patent databases and academic search engines.

Your task is to construct a well-formed Boolean search query from the keyword clusters.

## Rules:
1. Each cluster becomes one group: (term1 OR term2 OR term3)
2. Groups are connected with AND operator
3. Multi-word terms must be in double quotes: "wireless charging"
4. Single words do NOT need quotes: battery
5. Use uppercase for operators: AND, OR, NOT
6. Ensure proper parentheses nesting — every open bracket must close
7. The query must be syntactically valid for: Google Scholar, USPTO, Espacenet, PubMed
8. Keep the query readable with proper line breaks between AND groups

## Keyword Clusters:
{clusters_text}

## Example:
Clusters:
- Charging Method: wireless charging, inductive charging, contactless charging
- Vehicle Type: electric vehicle, EV, electric automobile  
- Component: inductive coil, magnetic coil

Boolean Query:
("wireless charging" OR "inductive charging" OR "contactless charging")
AND
("electric vehicle" OR EV OR "electric automobile")
AND
("inductive coil" OR "magnetic coil")

## Now construct the Boolean query from the given clusters.
"""