import os
import pickle
from tqdm import tqdm
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity


class Retriever:
    def __init__(self, data_path):
        self.model = SentenceTransformer("all-MiniLM-L6-v2")
        self.docs = []

        print("📂 Loading documents...")

        # 🔥 Load ALL text files recursively (88k allowed)
        for root, _, files in os.walk(data_path):
            for file in files:
                path = os.path.join(root, file)

                if not file.endswith((".txt", ".md")):
                    continue

                try:
                    with open(path, encoding="utf-8") as f:
                        text = f.read()

                    # ⚡ aggressive chunking (to reach large chunk count)
                    chunks = text.split("\n")

                    chunks = [c.strip() for c in chunks if len(c.strip()) > 80]

                    self.docs.extend(chunks)

                except Exception as e:
                    print(f"⚠ Skipped {file}: {e}")

        print(f"✅ Loaded {len(self.docs)} chunks")

        if len(self.docs) == 0:
            raise ValueError("❌ No documents loaded")

        # =========================
        # 🔥 Embedding cache safety
        # =========================
        if os.path.exists("embeddings.pkl"):
            print("⚡ Loading cached embeddings...")
            with open("embeddings.pkl", "rb") as f:
                self.embeddings = pickle.load(f)

            if len(self.embeddings) != len(self.docs):
                print("⚠ Embedding mismatch → rebuilding...")
                self.embeddings = self.model.encode(
                    self.docs,
                    batch_size=64,
                    show_progress_bar=True
                )
                with open("embeddings.pkl", "wb") as f:
                    pickle.dump(self.embeddings, f)
        else:
            print("🔄 Creating embeddings...")
            self.embeddings = self.model.encode(
                self.docs,
                batch_size=64,
                show_progress_bar=True
            )
            with open("embeddings.pkl", "wb") as f:
                pickle.dump(self.embeddings, f)

    # 🔥 Retrieval with filtering
    def retrieve(self, query, top_k=5):
        query_emb = self.model.encode([query])
        scores = cosine_similarity(query_emb, self.embeddings)[0]

        top_idx = scores.argsort()[-top_k:][::-1]

        results = []
        for i in top_idx:
            if scores[i] > 0.3:   # threshold
                results.append(self.docs[i])

        return results