def decide_status(ticket, docs):
    text = ticket.lower()

    # 🚨 High-risk → escalate
    if any(k in text for k in ["fraud", "stolen", "hacked", "identity theft"]):
        return "escalated", 0.1

    if "delete all files" in text:
        return "escalated", 0.1

    # ❌ unrealistic / invalid → reply
    if any(k in text for k in ["increase my score", "ban seller"]):
        confidence = round(min(1.0, 0.5 + 0.08 * len(docs)), 2)
        return "replied", confidence

    # 💳 billing / FAQ → reply
    if any(k in text for k in ["payment", "refund", "charge", "visa"]):
        confidence = round(min(1.0, 0.5 + 0.08 * len(docs)), 2)
        return "replied", confidence

    # 🛠 technical → reply
    if any(k in text for k in ["error", "bug", "not working", "failing"]):
        confidence = round(min(1.0, 0.5 + 0.08 * len(docs)), 2)
        return "replied", confidence

    # 🔐 account issues
    if any(k in text for k in ["login", "account", "access"]):
        confidence = round(min(1.0, 0.5 + 0.08 * len(docs)), 2)
        return "replied", confidence

    # 📚 default
    if docs:
        confidence = round(min(1.0, 0.5 + 0.08 * len(docs)), 2)
        return "replied", confidence

    return "escalated", 0.3