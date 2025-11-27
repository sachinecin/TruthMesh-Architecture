# TruthMesh — Deterministic Signal-Check Architecture

## Overview

TruthMesh reframes post-generation evaluation as deterministic signal processing rather than probabilistic meta-reasoning. Instead of running an additional LLM to "judge" an LLM, TruthMesh decomposes outputs into distinct semantic bands, attaches cryptographic lineage to factual claims, and deterministically fuses the final response by entropy-weighted rules.

Key components
- **Spectral Semantic Decomposition (SSD)**: separate logic, factual claims, syntax, and safety signals so each is validated by the appropriate deterministic verifier.
- **Causal Provenance Hashing (CPH)**: assign a verifiable hash to each claim that links it back to a retrieved source (embedding/document). Claims without valid hashes are rejected.
- **Entropy-Weighted Fusion**: re-assemble the final response by locking low-entropy (stable) segments and pruning or flagging high-entropy segments.

## Component details

### Spectral Semantic Decomposition (SSD)

SSD is not a single model but a deterministic decomposition pipeline. The objective is to produce independent bands that can be validated by specialized verifiers:

- Logic band: the reasoning steps, causal chains, or argument structure.
- Fact band: atomic factual claims requiring external validation.
- Syntax band: grammatical correctness and fluency checks.
- Safety band: policy checks and forbidden content detection.

Each band should be designed so the verifier can be deterministic and auditable (rules, symbolic checks, or deterministic model outputs with a fixed seed).

### Causal Provenance Hashing (CPH)

CPH enforces lineage by computing a deterministic hash over the triple: (source-identifier, source-text, claim-text). The hash is stored alongside the claim in the response. During verification, the system recomputes the hash and rejects the claim if it doesn't match.

Characteristics:
- Deterministic and fast (SHA-based in prototypes).
- Forces a strict document-level or embedding-level provenance requirement.
- Enables offline auditability and mathematical rejection of ungrounded claims.

### Entropy-Weighted Fusion

The Fusion Controller reassembles the final output using a deterministic entropy metric. Low-entropy (low information uncertainty) segments are locked and included; high-entropy segments are either pruned, annotated with a "low-confidence" marker, or requested for human review.

Entropy can be computed from signal-level distributions (e.g., semantic similarity scores, token-level probability distribution, or simple textual entropy heuristics for prototypes).

## Flow (simplified)

1. LLM produces draft response.
2. SSD splits the response into bands and per-claim units.
3. Each factual unit is mapped to retrieval results; a CPH is computed and attached.
4. Verifiers validate logic (consistency checks), CPH (lineage), syntax, and safety.
5. Fusion Controller uses entropy metrics to lock/prune segments and assemble final response.

## Prototype guidance

This repository includes a tiny prototype (no external deps) that demonstrates CPH, a simple SSD heuristic, and an entropy-based fusion. The prototype is a proof-of-concept and not production-ready — replace heuristics with robust retrieval, embedding alignment, and secure provenance stores for production.

## Adoption notes

- Enforce immutable storage for source documents and canonical identifiers to make CPH meaningful.
- For enterprise adoption, integrate with trusted retrieval systems and secure logging to support audits and compliance.
- Provide human-in-the-loop review for high-entropy pruned segments.

## References

- This repo: prototype primitives and design notes.

## Causal Graph (Mermaid)

```mermaid
classDiagram
	class SemanticWave {
		+String content
		+float entropy_score
		+Hash provenance_id
		+verify_lineage()
	}
	class LogicBand {
		+List[Operators] reasoning_chain
		+validate_syntax()
	}
	class FactBand {
		+List[Entities] named_entities
		+check_vector_db()
	}

	SemanticWave <|-- LogicBand
	SemanticWave <|-- FactBand
	SemanticWave : +Result is_verified
```

