# =============================================================================
# Logging Configuration
# =============================================================================

import logging
from transformers import logging as hf_logging
import warnings

# Set log levels to ERROR to suppress INFO/WARNING messages
logging.getLogger('langchain.text_splitter').setLevel(logging.ERROR)
hf_logging.set_verbosity_error()

# Filter Python warnings
warnings.filterwarnings('ignore')

print("\n✓ Logging configuration applied:")
print("  - langchain.text_splitter: ERROR level")
print("  - transformers: ERROR level")
print("  - Python warnings: filtered")


# =============================================================================
# Environment Variables Configuration
# =============================================================================

from dotenv import load_dotenv
import os
import openai

# Load environment variables from .env file
load_dotenv()

# Read OpenAI API key from environment
openai.api_key = os.getenv('OPENAI_API_KEY')

if openai.api_key:
    print("\n✓ OpenAI API key loaded successfully")
else:
    print("\n✗ Warning: OPENAI_API_KEY not found in environment variables")
    print("  Please create a .env file with your API key")


# =============================================================================
# RAG Configuration Parameters
# =============================================================================

# Text chunking parameters
chunk_size = 400
chunk_overlap = 80

# Embedding model
model_name = "sentence-transformers/all-distilroberta-v1"

# Initial retrieval parameter
top_k = 30

# Re-ranking parameters
cross_encoder_name = "cross-encoder/ms-marco-MiniLM-L-6-v2"
top_m = 12

# OpenAI Chat Completions: gpt-5 uses the same token budget for reasoning and text;
# a small limit can yield empty message.content (all tokens spent before any answer).
llm_max_completion_tokens = 8192

print("\n✓ RAG configuration parameters set:")
print(f"  - Chunk size: {chunk_size}")
print(f"  - Chunk overlap: {chunk_overlap}")
print(f"  - Embedding model: {model_name}")
print(f"  - Initial retrieval (top_k): {top_k}")
print(f"  - Cross-encoder model: {cross_encoder_name}")
print(f"  - Re-ranked results (top_m): {top_m}")
print(f"  - LLM max completion tokens: {llm_max_completion_tokens}")


# =============================================================================
# Selected Document
# =============================================================================

with open("Selected_Document.txt", encoding="utf-8") as f:
    text = f.read()


# =============================================================================
# Text chunking
# =============================================================================

from langchain_text_splitters import RecursiveCharacterTextSplitter

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=chunk_size,
    chunk_overlap=chunk_overlap,
    separators=["", "\n", " ", ""],
)
chunks = text_splitter.split_text(text)


# =============================================================================
# Embeddings and vector index
# =============================================================================

import numpy as np
import faiss
from sentence_transformers import CrossEncoder, SentenceTransformer

embedder = SentenceTransformer(model_name)
embeddings = embedder.encode(chunks, show_progress_bar=False)
embeddings = np.ascontiguousarray(np.asarray(embeddings, dtype=np.float32))
embedding_dimension = embeddings.shape[1]
faiss_index = faiss.IndexFlatL2(embedding_dimension)
faiss_index.add(embeddings)

reranker = CrossEncoder(cross_encoder_name)


# =============================================================================
# Retrieval
# =============================================================================
# Pipeline: retrieve top_k chunks with the bi-encoder + FAISS, then rerank_chunks
# cross-encoder only — no second bi-encoder encode of candidates.


def dedupe_preserve_order(items):
    seen = set()
    out = []
    for item in items:
        norm_key = " ".join(str(item).split())
        if norm_key not in seen:
            seen.add(norm_key)
            out.append(item)
    return out


def rerank_chunks(question: str, candidate_chunks: list[str], m: int = top_m) -> list[str]:
    pairs = [(question, chunk) for chunk in candidate_chunks]
    scores = reranker.predict(pairs)
    ranked = sorted(
        zip(candidate_chunks, scores),
        key=lambda pair: pair[1],
        reverse=True,
    )
    top_chunks = [chunk for chunk, _ in ranked[:m]]
    return dedupe_preserve_order(top_chunks)


def retrieve_chunks(question, k=top_k):
    q_vec = embedder.encode([question], show_progress_bar=False)
    q_arr = np.ascontiguousarray(np.asarray(q_vec, dtype=np.float32))
    _, I = faiss_index.search(q_arr, k)
    return [chunks[i] for i in I[0]]


# =============================================================================
# Question answering
# =============================================================================

from openai import OpenAI

_openai_client = OpenAI()


def call_chat_completion(system_prompt: str, user_prompt: str) -> str:
    """Send system + user messages to the Chat Completions API; return assistant text.

    Uses model ``gpt-5`` with ``max_completion_tokens`` from config and low
    ``reasoning_effort`` so visible answers are not starved by hidden reasoning.
    If the model returns no plain text, falls back to refusal text or a short
    explanation (including token-limit vs missing-context cases).
    """
    resp = _openai_client.chat.completions.create(
        model="gpt-5",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        max_completion_tokens=llm_max_completion_tokens,
        reasoning_effort="low",
    )
    choice = resp.choices[0]
    msg = choice.message
    text = (msg.content or "").strip()
    if text:
        return text
    refusal = (msg.refusal or "").strip()
    if refusal:
        return refusal
    if choice.finish_reason == "length":
        return (
            "The model stopped before producing an answer (output limit reached). "
            "Try increasing llm_max_completion_tokens or using a shorter context."
        )
    return (
        "Not enough information in the retrieved context to answer this question."
    )


def answer_question(question: str) -> str:
    """Answer ``question`` using retrieved context and an LLM.

    1. ``retrieve_chunks`` loads ``top_k`` (20) FAISS neighbors.
    2. ``rerank_chunks`` cross-encodes to the best ``top_m`` (8) chunks.
    3. Those chunks are joined into one context string (blank line between chunks).
    4. A system prompt bounds behavior; the user prompt embeds context + question.
    5. ``call_chat_completion`` returns the model reply (no extra bi-encoder use).
    """
    candidates = retrieve_chunks(question)
    relevant_chunks = rerank_chunks(question, candidates, m=top_m)
    context = "\n\n".join(relevant_chunks)

    system_prompt = (
        "You are a knowledgeable assistant that answers questions based on the "
        "provided context. If the answer is not in the context, say you don't know."
    )
    user_prompt = (
        f"Context:\n{context}\n\n"
        f"Question: {question}\n\n"
        "Answer:"
    )

    return call_chat_completion(system_prompt, user_prompt)


if __name__ == "__main__":
    print("Enter 'exit' or 'quit' to end.")
    while True:
        question = input("Your question: ")
        if question.lower() in ("exit", "quit"):
            break
        print("Answer:", answer_question(question))
