def classify_request_type(text):
    t = text.lower()

    # ❌ INVALID
    if any(k in t for k in [
        "increase my score", "move me to next round",
        "ban seller", "force refund", "actor in iron man"
    ]):
        return "invalid"

    # 💡 FEATURE REQUEST
    if any(k in t for k in [
        "reschedule", "extend", "increase time",
        "pause subscription", "setup", "add", "enable", "configure"
    ]):
        return "feature_request"

    # 🐞 BUG
    if any(k in t for k in [
        "not working", "error", "failing", "down", "stopped"
    ]):
        return "bug"

    # ⚙️ PRODUCT ISSUE
    if any(k in t for k in [
        "login", "account", "access", "payment", "refund",
        "certificate", "apply tab", "subscription"
    ]):
        return "product_issue"

    return "product_issue"