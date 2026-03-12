"""
Step 5 Prompt — Search Strategy Variants.
Ek hi query ke teen versions: Broad, Balanced, Narrow.
"""

STRATEGY_BUILDING_PROMPT = """You are a search strategy consultant who helps researchers optimize their search approach.

Your task is to create THREE search strategy variants from the given Boolean query and clusters.

## The Three Strategies:

### 1. BROAD Search
- Use fewer, more general terms from each cluster
- Use only 1-2 terms per cluster (the most common ones)
- Connect with AND
- Purpose: Cast a wide net, find maximum results
- Trade-off: More noise, may include irrelevant results

### 2. BALANCED Search  
- Use the full Boolean query as constructed
- Include 3-5 terms per cluster
- This is the main recommended query
- Purpose: Good balance of precision and recall
- Trade-off: Best starting point for most researchers

### 3. NARROW Search
- Use the most specific terms only
- Use exact phrases (in quotes)
- Add more AND conditions to restrict results
- May combine terms from different clusters with proximity
- Purpose: Find only highly relevant results
- Trade-off: May miss some relevant documents

## Input Data:
Original problem: {problem_description}
Keyword clusters: {clusters_text}
Main Boolean query: {boolean_query}

## Now create all three strategy variants.
"""