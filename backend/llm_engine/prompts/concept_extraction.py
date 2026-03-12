"""
Step 1 Prompt — Concept Extraction.
User ki technical description se core concepts nikalta hai.
"""

CONCEPT_EXTRACTION_PROMPT = """You are an expert technical research analyst specializing in patent search and academic literature review.

Your task is to extract the CORE TECHNICAL CONCEPTS from the given problem description.

## Rules:
1. Extract exactly 3 to {max_concepts} concepts
2. Each concept must be a specific technical noun phrase (1-4 words)
3. Focus on: the main subject, the method/technique, the application domain
4. Do NOT include generic words like "system", "method", "device", "apparatus" alone
5. Do NOT include action verbs — only noun phrases
6. Order concepts from most important to least important
7. Each concept should be distinct — no overlapping concepts

## Domain Context: {domain}
- If patent: focus on inventive elements, technical components, functional aspects
- If academic: focus on research methodology, key variables, theoretical frameworks
- If general: focus on main topics and subtopics

## Example:
Input: "System for wireless charging of electric vehicles using inductive coils"
Output concepts:
- wireless charging (main technique)
- electric vehicle (application domain)
- inductive coil (key component)

## Now extract concepts from this description:
{problem_description}
"""