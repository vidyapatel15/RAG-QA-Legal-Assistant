from flask import Flask, request, jsonify
from flask_cors import CORS
import os

# Import your RAG components
import os
os.environ["TRANSFORMERS_NO_TF"] = "1"
os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"

import chromadb
from sentence_transformers import SentenceTransformer
from transformers import AutoTokenizer, AutoModelForCausalLM
import torch


# ============================================
# Load ChromaDB
# ============================================
chroma_client = chromadb.PersistentClient(path="./contract_law_db")

try:
    collection = chroma_client.get_collection("contract_law_db")
except:
    raise Exception("❌ Collection not found!")

# Load embedder and LLM
embedder = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

model_name = "Qwen/Qwen2.5-0.5B-Instruct"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForCausalLM.from_pretrained(
    model_name,
    torch_dtype=torch.float32,
    device_map="cpu"
)


# ============================================
# RAG Function
# ============================================
def ask_rag(query):
    q_emb = embedder.encode(query).tolist()

    results = collection.query(
        query_embeddings=[q_emb],
        n_results=3
    )

    docs = results["documents"][0]
    context = "\n\n".join(docs)

    prompt = f"""
Answer using ONLY the context below.

CONTEXT:
{context}

QUESTION:
{query}

ANSWER:
"""

    inputs = tokenizer(prompt, return_tensors="pt")
    output_ids = model.generate(
        **inputs,
        max_new_tokens=300,
        do_sample=True,
        top_p=0.9,
        temperature=0.4
    )

    answer = tokenizer.decode(output_ids[0], skip_special_tokens=True)

    if "ANSWER:" in answer:
        answer = answer.split("ANSWER:")[-1].strip()

    return answer


# ============================================
# Flask App
# ============================================
app = Flask(__name__)
CORS(app)  # allow HTML to call API

@app.route("/ask", methods=["POST"])
def ask():
    data = request.get_json()
    query = data.get("question")

    if not query:
        return jsonify({"error": "Missing question"}), 400

    answer = ask_rag(query)
    return jsonify({"answer": answer})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)


