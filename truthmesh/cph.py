"""Causal Provenance Hashing (CPH) - minimal deterministic implementation.

Functions:
- `causal_hash(claim, source_id, source_text)` -> hex hash
- `validate_causal_hash(claim, source_id, source_text, expected_hash)` -> bool

This is intentionally simple: SHA-256 over a stable concatenation.
"""
from __future__ import annotations
import hashlib


def _normalize(s: str) -> str:
    return "".join(s.strip().split())


def causal_hash(claim: str, source_id: str, source_text: str) -> str:
    """Compute a deterministic causal hash for a claim and its source.

    The algorithm concatenates `source_id`, normalized `source_text`, and normalized `claim`
    with a separator and returns the SHA-256 hex digest.
    """
    joined = f"{source_id}|{_normalize(source_text)}|{_normalize(claim)}"
    h = hashlib.sha256(joined.encode("utf-8")).hexdigest()
    return h


def validate_causal_hash(claim: str, source_id: str, source_text: str, expected_hash: str) -> bool:
    """Return True if recomputed hash matches `expected_hash`.
    """
    return causal_hash(claim, source_id, source_text) == expected_hash
