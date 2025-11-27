"""Entropy-Weighted Fusion - minimal deterministic fusion controller.

Provides a `fuse` function that accepts bands (from SSD) and prunes high-entropy segments.
Entropy is computed over character distribution as a simple, deterministic signal.
"""
from __future__ import annotations
from collections import Counter
import math
from typing import Dict, List


def char_entropy(s: str) -> float:
    if not s:
        return 0.0
    counts = Counter(s)
    total = sum(counts.values())
    ent = 0.0
    for _, c in counts.items():
        p = c / total
        ent -= p * math.log2(p)
    return ent


def fuse(bands: Dict[str, List[str]], entropy_threshold: float = 4.5) -> Dict[str, object]:
    """Fuse bands into a deterministic final output.

    - Keeps segments whose character entropy <= `entropy_threshold`.
    - Marks pruned segments in `pruned`.
    Returns a dict: {"locked": [..], "pruned": [..], "final_text": str}
    """
    locked = []
    pruned = []

    # Prefer low-entropy factual/logic segments first, then syntax
    order = ("facts", "logic", "syntax")
    for band in order:
        for seg in bands.get(band, []):
            e = char_entropy(seg)
            if e <= entropy_threshold:
                locked.append(seg)
            else:
                pruned.append({"segment": seg, "entropy": e, "band": band})

    # Deduplicate locked segments while preserving order (bands define priority)
    seen = set()
    unique_locked = []
    for seg in locked:
        if seg not in seen:
            seen.add(seg)
            unique_locked.append(seg)

    final_text = " ".join(unique_locked)
    return {"locked": unique_locked, "pruned": pruned, "final_text": final_text}
