import pandas as pd
import os
import time
from tqdm import tqdm

from classifier import classify_request_type
from retriever import Retriever
from decision import decide_status
from responder import generate_response
from utils import log_ticket, LOG_PATH

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

support_folder = os.path.join(BASE_DIR, "support_tickets")
data_folder = os.path.join(BASE_DIR, "data")
output_dir = os.path.join(BASE_DIR, "output")

os.makedirs(output_dir, exist_ok=True)

# reset log
with open(LOG_PATH, "w", encoding="utf-8") as f:
    f.write("=== New Run ===\n\n")
print("LOG FILE:", LOG_PATH)
# load CSV
csv_file = [f for f in os.listdir(support_folder) if "support" in f.lower() and "sample" not in f.lower()][0]
df = pd.read_csv(os.path.join(support_folder, csv_file))

text_col = [c for c in df.columns if c.lower() in ["issue", "ticket", "text"]][0]

retriever = Retriever(data_path=data_folder)

results = []
start = time.time()

for _, row in tqdm(df.iterrows(), total=len(df), desc="Processing"):
    ticket = str(row[text_col])
    text = ticket.lower()

    request_type = classify_request_type(ticket)
    docs = retriever.retrieve(ticket)
    status, confidence = decide_status(ticket, docs)

    # product area
    if "fraud" in text or "stolen" in text:
        product_area = "security"
    elif "payment" in text or "refund" in text or "visa" in text:
        product_area = "billing"
    elif "login" in text or "account" in text:
        product_area = "account_access"
    elif "error" in text or "bug" in text:
        product_area = "technical"
    else:
        product_area = "general"

    response = generate_response(ticket, docs, status)

    if status == "escalated":
        justification = f"High-risk or unsafe request (confidence={confidence}) → escalated."
    else:
        justification = f"Grounded response using retrieved docs (confidence={confidence})."

    log_ticket(ticket, request_type, status, product_area, docs, confidence)

    results.append({
        "status": status,
        "product_area": product_area,
        "response": response,
        "justification": justification,
        "request_type": request_type
    })

# save output
out_path = os.path.join(output_dir, "output.csv")
pd.DataFrame(results).to_csv(out_path, index=False)

print(f"✅ Output saved to {out_path}")
print(f"⏱ Time: {round(time.time() - start, 2)}s")