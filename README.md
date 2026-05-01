# 🧠 Support Ticket Automation Agent (HackerRank Orchestrate)

## 📌 Overview

This project implements an AI-powered support ticket agent that processes incoming tickets and produces structured outputs:

* `status` → replied / escalated
* `product_area` → domain classification
* `response` → grounded answer
* `justification` → reasoning trace
* `request_type` → ticket category

The system is designed using a **Retrieval-Augmented Generation (RAG)** approach combined with **rule-based decision logic** for safety and determinism.

---

## ⚙️ Architecture

The solution follows a modular pipeline:

```
Ticket → Classification → Retrieval → Decision → Response → Logging → Output CSV
```

### Components

* **classifier.py**

  * Classifies request into:

    * `product_issue`
    * `bug`
    * `feature_request`
    * `invalid`

* **retriever.py**

  * Loads support documents from `/data`
  * Creates embeddings using a sentence-transformer model
  * Retrieves top-k relevant chunks using cosine similarity

* **decision.py**

  * Determines:

    * `status` (replied / escalated)
    * `confidence` (based on similarity score)
  * Handles:

    * low confidence
    * sensitive requests (fraud, security, etc.)

* **responder.py**

  * Generates responses grounded strictly in retrieved documents

* **utils.py**

  * Logging system (`log.txt`)
  * Tracks each decision step for transparency

* **main.py**

  * Orchestrates the full pipeline
  * Produces final `output.csv`

---

## 🧪 Approach

### 1. Retrieval-Augmented Generation (RAG)

* All responses are grounded in the provided `/data` corpus
* Prevents hallucination
* Ensures traceability

---

### 2. Similarity-Based Confidence

* Confidence is computed from cosine similarity between:

  * ticket embedding
  * retrieved document embeddings

```
confidence = average(top_k similarity scores)
```

* Used for escalation decisions:

  * `< 0.35` → escalate
  * `>= 0.35` → respond

---

### 3. Rule-Based Decision Layer

Ensures safe and deterministic behavior:

* Always escalate:

  * fraud / stolen / hacked
  * security vulnerabilities
  * destructive requests

* Escalate if:

  * low similarity (not grounded)
  * invalid query

---

### 4. Request Type Classification

Keyword-based classification:

| Type            | Description                |
| --------------- | -------------------------- |
| product_issue   | General support queries    |
| bug             | System errors/failures     |
| feature_request | Requests for new features  |
| invalid         | Out-of-scope / non-support |

---

### 5. Product Area Detection

Maps tickets to domains:

* billing
* technical
* account_access
* security
* general

---

## 📂 Project Structure

```
project/
│
├── code/
│   ├── main.py
│   ├── classifier.py
│   ├── retriever.py
│   ├── decision.py
│   ├── responder.py
│   └── utils.py
│
├── data/                # Support documentation corpus
├── support_tickets/     # Input CSV
├── output/              # Generated output.csv
├── log.txt              # Execution trace
└── README.md
```

---

## 🚀 Setup Instructions

### 1. Clone repository

```bash
git clone <repo-url>
cd project
```

---

### 2. Create virtual environment

```bash
python -m venv venv
venv\Scripts\activate   # Windows
```

---

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

If not available:

```bash
pip install pandas tqdm scikit-learn sentence-transformers
```

---

### 4. Run the pipeline

```bash
python code/main.py
```

---

## 📊 Output

### output/output.csv

Contains:

| status | product_area | response | justification | request_type |

---

### log.txt

Tracks:

* ticket
* classification
* confidence
* retrieved docs count
* timestamp

Used for evaluation of **AI fluency and reasoning**

---

## ⚠️ Assumptions & Trade-offs

* No labeled dataset → avoided supervised ML

* Used RAG for:

  * grounding
  * explainability
  * faster development

* Rule-based classification ensures:

  * deterministic outputs
  * easier debugging

---

## 🚨 Failure Modes

* Ambiguous tickets → may misclassify request_type
* Low similarity → over-escalation possible
* Keyword-based logic → limited semantic understanding

---

## 🔧 Future Improvements

* Replace rule-based classifier with fine-tuned ML model
* Improve semantic intent detection
* Add hybrid scoring (similarity + LLM confidence)
* Better multilingual handling

---

## 🎯 Key Strengths

* Grounded responses (no hallucination)
* Clear escalation logic
* Deterministic and reproducible
* Modular and extensible design

---

## 🧑‍💻 Author Notes

This system was intentionally designed to balance:

* **accuracy**
* **safety**
* **interpretability**

All major decisions (retrieval, classification, escalation) are transparent and explainable.

---
