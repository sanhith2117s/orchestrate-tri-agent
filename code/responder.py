import os

def generate_response(ticket, docs, status):
    if status == "escalated":
        return "This issue requires human support and has been escalated."

    # special handling
    text = ticket.lower()
    if "visa" in text and "merchant" in text:
        return "Please contact your issuing bank to dispute the charge. Visa does not directly handle merchant disputes."

    context = "\n".join(docs[:3])

    # 🔥 Simple LLM-style grounded response
    response = f"""Based on support documentation:

{context}

Answer:
We recommend following the above guidance. If the issue persists, please contact support."""

    return response