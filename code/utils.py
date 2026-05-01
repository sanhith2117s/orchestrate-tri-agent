import os
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOG_PATH = os.path.join(BASE_DIR, "output", "log.txt")

def log_ticket(ticket, request_type, status, product_area, docs, confidence):
    with open(LOG_PATH, "a", encoding="utf-8") as f:
        f.write(
            f"{datetime.now()} | {request_type} | {status} | {product_area} | "
            f"confidence={confidence} | docs={len(docs)}\n{ticket}\n\n"
        )