# GRONK — REFERENCES OF RECORD (the mind, not the chassis)

Filed 2026-12-21 at Rick's order. References only — NOTHING of Grok's is downloaded,
bundled, or copied into Minty Moe. These are the public references the Gronk seat
consults for updates, the same pattern as EYES.md: credited by name, under their
authors' licenses.

## Rick's ruling (2026-12-21)
"We're going to make a baby Gronk — we just need his mind, not his chassis.
We don't need his library, we'll build our own."
- THE MIND = the architecture/design pattern (below). That is what the seat studies.
- NOT THE CHASSIS = not the 314B body, not the server hardware it needs.
- NOT HIS LIBRARY = not his trained weights/knowledge. Minty Moe builds her OWN library.
- Baby Gronk is built from scratch — from the ground up ("from DOS," Rick's words) —
  on installation, and grown like Minty Moe (Amendments 30, 37).

## The references (verified 2026-12-21 from xAI's own sources)
- Code + design: https://github.com/xai-org/grok-1 — xAI's official Grok-1 repo
  (52,262 stars, 8,520 forks at check). License: Apache 2.0 (code AND weights).
- Weights listing (reference only — NOT pulled): https://huggingface.co/xai-org/grok-1
  (Apache 2.0; also distributed by torrent magnet in the repo README).

## The mind — Grok-1 architecture, as published by xAI
- Parameters: 314B total (the chassis we do NOT take)
- Architecture: Mixture of 8 Experts (MoE); 2 experts used per token
- Layers: 64
- Attention: 48 query heads, 8 key/value heads
- Embedding size: 6,144
- Tokenization: SentencePiece, 131,072-token vocabulary
- Rotary embeddings (RoPE); activation sharding; 8-bit quantization support
- Maximum sequence length: 8,192 tokens

## How the seat uses this
The Gronk seat (Amendment 38) studies the MoE pattern — many specialists, a router
that wakes only the ones a question needs (2 of 8 per token) — scaled DOWN to baby
size for the machine Minty Moe actually runs on. Her library is her own: the
Reasoning Store and her own records, grown on installation, never Grok's weights.
