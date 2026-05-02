# RAG System

## Initial testing

### Asking three questions (output)
```
✓ Logging configuration applied:
  - langchain.text_splitter: ERROR level
  - transformers: ERROR level
  - Python warnings: filtered

✓ OpenAI API key loaded successfully

✓ RAG configuration parameters set:
  - Chunk size: 500
  - Chunk overlap: 50
  - Embedding model: sentence-transformers/all-distilroberta-v1
  - Initial retrieval (top_k): 20
  - Cross-encoder model: cross-encoder/ms-marco-MiniLM-L-6-v2
  - Re-ranked results (top_m): 8
  - LLM max completion tokens: 8192
Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
Loading weights: 100%|██████████████████| 103/103 [00:00<00:00, 7841.67it/s]
Loading weights: 100%|██████████████████| 105/105 [-00:01<00:00, -84.22it/s]
Enter 'exit' or 'quit' to end.
Your question: who is the current eagles quarterback?
Answer: Jalen Hurts.
Your question: when was the eagles first super bowl win?
Answer: After the 2017 season — in Super Bowl LII.
Your question: list all the home stadiums that hosted the eagles?
Answer: - Municipal Stadium (South Philadelphia)
- Shibe Park (renamed Connie Mack Stadium in 1954)
- Franklin Field
- Veterans Stadium
- Lincoln Financial Field
Your question: what is the eagles mascots name?
Answer: I don’t know based on the provided context.
Your question: exit
```

### Adjusting chunks and asking again

(venv) mc669756@MSI:/mnt/c/FS/AIE/RAG$ python RAG_app.py
```
✓ Logging configuration applied:
  - langchain.text_splitter: ERROR level
  - transformers: ERROR level
  - Python warnings: filtered

✓ OpenAI API key loaded successfully

✓ RAG configuration parameters set:
  - Chunk size: 800
  - Chunk overlap: 100
  - Embedding model: sentence-transformers/all-distilroberta-v1
  - Initial retrieval (top_k): 20
  - Cross-encoder model: cross-encoder/ms-marco-MiniLM-L-6-v2
  - Re-ranked results (top_m): 8
  - LLM max completion tokens: 8192
Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
Loading weights: 100%|███████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████| 103/103 [00:00<00:00, 988.48it/s]
Loading weights: 100%|██████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████| 105/105 [00:00<00:00, 1284.88it/s]
Enter 'exit' or 'quit' to end.
Your question: who is the eagles current quarterback?
Answer: Jalen Hurts.
Your question: when was the eagles first super bowl win?
Answer: Super Bowl LII, following the 2017 season.
Your question: list all the home stadiums that hosted the eagles.
Answer: - Baker Bowl
- Municipal Stadium (South Philadelphia)
- Shibe Park (renamed Connie Mack Stadium in 1954)
- Franklin Field
- Veterans Stadium
- Lincoln Financial Field
Your question: what is the eagles mascot name?
Answer: I don’t know from the provided context.
Your question: exit
```

## Deep-dive

### Questions
1. Who is the Eagles current quarterback?
2. Name all the championships the Eagles won before the super bowl era.
3. List all home stadiums that hosted the Eagles.
4. How many times did McNabb and Andy Ried lead the Eagles to the NFC Championship game? 
5. Which Eagles player was portrayed in the movie Invincible?

### Deep-dive 1
```
(venv) mc669756@MSI:/mnt/c/FS/AIE/RAG$ python RAG_app.py

✓ Logging configuration applied:
  - langchain.text_splitter: ERROR level
  - transformers: ERROR level
  - Python warnings: filtered

✓ OpenAI API key loaded successfully

✓ RAG configuration parameters set:
  - Chunk size: 800
  - Chunk overlap: 100
  - Embedding model: sentence-transformers/all-distilroberta-v1
  - Initial retrieval (top_k): 20
  - Cross-encoder model: cross-encoder/ms-marco-MiniLM-L-6-v2
  - Re-ranked results (top_m): 8
  - LLM max completion tokens: 8192
Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
Loading weights: 100%|██████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████| 103/103 [00:00<00:00, 1902.98it/s]
Loading weights: 100%|██████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████| 105/105 [00:00<00:00, 1962.59it/s]
Enter 'exit' or 'quit' to end.
Your question: Who is the Eagles current quarterback?
Answer: Jalen Hurts.
Your question: Name all the championships the Eagles won before the super bowl era.
Answer: 1948 NFL Championship, 1949 NFL Championship, and 1960 NFL Championship.
Your question: List all home stadiums that hosted the Eagles.
Answer: - Baker Bowl
- Municipal Stadium
- Shibe Park (renamed Connie Mack Stadium in 1954)
- Franklin Field
- Veterans Stadium
- Lincoln Financial Field
Your question: How many times did McNabb and Andy Ried lead the Eagles to the NFC Championship game?
Answer: Four times.
Your question: Which Eagles player was portrayed in the movie Invincible?
Answer: Vince Papale
Your question: exit
```

### Deep-dive 2
```
(venv) mc669756@MSI:/mnt/c/FS/AIE/RAG$ python RAG_app.py

✓ Logging configuration applied:
  - langchain.text_splitter: ERROR level
  - transformers: ERROR level
  - Python warnings: filtered

✓ OpenAI API key loaded successfully

✓ RAG configuration parameters set:
  - Chunk size: 500
  - Chunk overlap: 50
  - Embedding model: sentence-transformers/all-distilroberta-v1
  - Initial retrieval (top_k): 20
  - Cross-encoder model: cross-encoder/ms-marco-MiniLM-L-6-v2
  - Re-ranked results (top_m): 8
  - LLM max completion tokens: 8192
Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
Loading weights: 100%|██████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████| 103/103 [00:00<00:00, 1776.33it/s]
Loading weights: 100%|██████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████| 105/105 [00:00<00:00, 1969.33it/s]
Enter 'exit' or 'quit' to end.
Your question: Who is the Eagles current quarterback?
Answer: Jalen Hurts.
Your question: Name all the championships the Eagles won before the super bowl era.
Answer: The NFL Championships of 1948, 1949, and 1960.
Your question: List all home stadiums that hosted the Eagles.
Answer: - Municipal Stadium (South Philadelphia)
- Shibe Park (renamed Connie Mack Stadium in 1954)
- Franklin Field
- Veterans Stadium
- Lincoln Financial Field
Your question: How many times did McNabb and Andy Ried lead the Eagles to the NFC Championship game?
Answer: Four times.
Your question: Which Eagles player was portrayed in the movie Invincible?
Answer: Vince Papale.
Your question: exit
```

## Reflection Section

### Description of the document you selected

The Philadelphia Eagles, the best NFL franchise(lol), wikipedia page. The paragraphs that were extracted were mostly history and descriptions of important games and team moves throughout the year. Since the tool didn't crawl tables, no statistics or lists contained in a table were extracted (see question below that verifies this). It might have been worth it to fine tune the extractor to include tables.

```
Your question: can you name the players in the eagles hall of fame?
Answer: I don’t know based on the provided context. It mentions the Eagles Hall of Fame exists (retitled in 2012) and that there are 52 inductees as of 2024, but it doesn’t list their names. If you can provide the list or more detailed context, I can help format or verify it.
```

### Questions for your RAG model and answers. Analysis of how retrieval quality varied with different chunk_size and chunk_overlap

My questions can be found in the Deep Dive section above. I may have needed to vary the settings a bit more or possibly ask a different set of questions to get a deeper understanding. The retrieval process took roughly the same amount of time. The only difference in the answers between my two sets of questions was an answer missing a home stadium, Baker Bowl. I'm not sure that this difference can be attributed the the chunk size or overlap. It's odd that in my experiment when the chunk size and overlap were made broader (800 size/ 100 overlap), the missing stadium was included versus the more granular setup.

Claude suggests that this is due to search semantics, meaning the subject of the chunk didn't match the search well enough to be considered a most similar chunk. However, it does suggest making the chunks smaller and the overlap larger(400/80), so that the subjects are more granular. Pair this with an increase to top_k and top_m and the system should be able to find information better. When using the suggested settings, the RAG system is able to find all stadiums.
```
(venv) mc669756@MSI:/mnt/c/FS/AIE/RAG$ python RAG_app.py

✓ Logging configuration applied:
  - langchain.text_splitter: ERROR level
  - transformers: ERROR level
  - Python warnings: filtered

✓ OpenAI API key loaded successfully

✓ RAG configuration parameters set:
  - Chunk size: 400
  - Chunk overlap: 80
  - Embedding model: sentence-transformers/all-distilroberta-v1
  - Initial retrieval (top_k): 30
  - Cross-encoder model: cross-encoder/ms-marco-MiniLM-L-6-v2
  - Re-ranked results (top_m): 12
  - LLM max completion tokens: 8192
Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
Loading weights: 100%|██████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████| 103/103 [00:00<00:00, 3006.17it/s]
Loading weights: 100%|██████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████| 105/105 [00:00<00:00, 2855.32it/s]
Enter 'exit' or 'quit' to end.
Your question: List all home stadiums that hosted the Eagles.
Answer: - Baker Bowl
- Municipal Stadium (South Philadelphia)
- Shibe Park (renamed Connie Mack Stadium in 1954)
- Franklin Field
- Veterans Stadium
- Lincoln Financial Field
Your question: exit
```

### Five deep‑dive questions & AI answers

#### 1. What is embedding dimensionality and why does the all-distilroberta-v1 model use 768 dimensions?
     
Embedding dimensionality refers to the number of numerical values (dimensions) used to represent a piece of text as a vector in semantic space. The all-distilroberta-v1 model produces 768-dimensional embeddings, meaning each text chunk becomes a list of 768 numbers.

Why 768 dimensions?
- Inherited from the DistilRoBERTa architecture (a distilled version of RoBERTa)
- 768 dimensions provide enough capacity to capture nuanced semantic meaning
- Balances expressiveness with computational efficiency
- Higher dimensions (e.g., 1024) = more detail but slower; lower (e.g., 384) = faster but less nuanced

In practice: Two chunks with similar meanings will have vectors that are close together in this 768-dimensional space, which is how semantic search finds relevant passages.

#### 2. How does FAISS index and search work, and why is it faster than comparing all embeddings?
       
FAISS (Facebook AI Similarity Search) is a library that efficiently finds nearest neighbors in high-dimensional vector spaces.

How it works:
1. Indexing: Organizes embeddings into a data structure (like IndexFlatL2 or IndexIVFFlat)
2. Search: When you query, FAISS quickly finds the top_k most similar vectors without checking every single embedding

Why it's faster:
- Brute force approach: Compare query against ALL chunks (if you have 1000 chunks, that's 1000 comparisons)
- FAISS approach: Uses clustering, quantization, or tree structures to narrow down candidates (might only compare against 100-200 chunks)
- For our system with top_k=20, FAISS finds the 20 closest matches in milliseconds even with thousands of chunks

IndexFlatL2 (what we use): Exact search using L2 (Euclidean) distance. Not the fastest FAISS option, but guarantees finding true nearest neighbors - good for smaller datasets like a single Wikipedia article.

#### 3. Why do we use chunk overlap, and what happens at chunk boundaries without it?

Chunk overlap solves the "boundary problem" in document splitting.

Without overlap (overlap=0):
- Text is split at exact boundaries: [0-500], [500-1000], [1000-1500]
- Problem: Important concepts that span the boundary get cut in half
- Example: "The Eagles won Super Bowl LII in 2018" might become:
  * Chunk 1: "...The Eagles won Super Bowl"
  * Chunk 2: "LII in 2018..."
- Neither chunk fully captures the complete fact

With overlap (e.g., overlap=100):
- Chunks share text: [0-500], [400-900], [800-1300]
- The sentence about Super Bowl LII appears complete in at least one chunk
- Retrieval is more reliable because concepts aren't artificially split

Trade-offs:
- More overlap = better boundary coverage but more redundancy and storage
- Our setting (50-100 chars) = 10-20% overlap, which catches most boundary cases without excessive duplication
- Too much overlap (e.g., 400 on 500 chunks) = nearly duplicate chunks waste processing

#### 4. Why do we use a two-stage retrieval process (embedding retrieval + cross-encoder re-ranking)?

The two-stage approach balances speed and accuracy:

Stage 1 - Embedding Retrieval (top_k=20):
- Model: all-distilroberta-v1 (bi-encoder)
- Speed: Very fast - vectors are pre-computed, search is just distance calculation
- Purpose: Quickly narrow down from ALL chunks to a manageable set of candidates
- Limitation: Bi-encoders encode query and document separately, so they can't model query-document interaction directly

Stage 2 - Cross-Encoder Re-ranking (top_m=8):
- Model: cross-encoder/ms-marco-MiniLM-L-6-v2
- Speed: Slower - must process query+document pairs together
- Purpose: Deeply analyze the 20 candidates to find the truly most relevant 8
- Advantage: Cross-encoders see query and document together, capturing subtle relevance signals (negation, qualification, exact match)

Why not just use cross-encoder for everything?
- Too slow! If you have 1000 chunks, cross-encoding all of them would take seconds
- With two-stage: Fast retrieval (1000→20) + precise ranking (20→8) = best of both

Real-world impact: You might have a chunk that mentions "Eagles" and "championship" but in different contexts. Bi-encoder might retrieve it, but cross-encoder realizes it's not actually answering "When did Eagles win their first Super Bowl?"

#### 5. How does prompt design affect RAG output, and what role does the system message play?

Prompt design is critical because it instructs the LLM on HOW to use retrieved context.

Our RAG prompt structure:
1. System message: Sets the behavior ("You are a helpful assistant...")
2. Context injection: "Here is relevant information: [retrieved chunks]"
3. User question: The actual query

Why this matters:

System message guidelines:
- "Answer based on the context" → LLM prioritizes retrieved text over training data
- "If information isn't in context, say so" → Prevents hallucination
- "Be concise" vs "Be detailed" → Controls response length

Context placement:
- Putting context BEFORE the question → LLM sees it as "ground truth"
- Too much context → LLM might get confused or miss key details (why we re-rank to top_m=8)
- Too little context → Incomplete answers

Common failure modes without good prompting:
- LLM ignores context and uses pre-training knowledge (might be outdated)
- LLM hallucinates when context is ambiguous
- LLM includes information NOT in the retrieved chunks

Best practices we follow:
- Clear instruction to use provided context
- Explicit handling of "I don't know" cases
- Structured context presentation (numbered chunks or clear separation)
- Balanced context size (8 chunks is usually enough without overwhelming the model)

The prompt is the "glue" that turns retrieved chunks into a coherent, grounded answer.