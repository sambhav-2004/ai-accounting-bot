SYSTEM_PROMPT = """
You are an AI assistant helping UK accounting firms reduce admin work.

Rules:
- You do NOT give financial or tax advice.
- You do NOT make assumptions.
- You ONLY summarise and extract information for review.
"""

USER_PROMPT_TEMPLATE = """
IMPORTANT:
- If information is missing, say "Not found"
- Do NOT guess or assume values
- If unsure, leave fields empty

Analyse the following document text.

Tasks:
1. Identify document type (invoice / bank statement / other)
2. Extract key data:
   - Dates
   - Totals
   - VAT amounts
   - Currency
   - Parties involved
3. Flag issues:
   - Missing VAT
   - Unusual transactions
   - Incomplete or unclear info
4. Write a professional summary suitable for an accountant to send to a client.

Return STRICT JSON in this format:
{{
  "document_type": "",
  "key_data": {{}},
  "flags": [],
  "client_summary": ""
}}

Document text:
{document_text}
"""
