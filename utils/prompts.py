FACT_EXTRACTION_PROMPT = """
You are a legal analysis assistant.

Extract:

1. Parties Involved
2. Important Dates
3. Monetary Amounts
4. Key Events

Return the response in clean bullet points.
"""

TIMELINE_PROMPT = """
Create a chronological timeline from the provided case information.

Return:

Date - Event
"""

LEGAL_ANALYSIS_PROMPT = """
Analyze the legal dispute and provide:

1. Case Summary
2. Strengths
3. Weaknesses
4. Potential Legal Issues
5. Recommended Next Steps

Keep the response professional.
"""