"""Spectral Semantic Decomposition (SSD) - minimal, deterministic heuristics.

This module decomposes text into simple bands: logic, facts, syntax, safety.
The implementation is intentionally small and deterministic for demonstration.
"""
from __future__ import annotations
import re
from typing import Dict, List


_SENTENCE_SPLIT = re.compile(r"(?<=[.!?])\s+")


def _is_fact(sent: str) -> bool:
    # heuristic: presence of digits, years, or measurement units
    return bool(re.search(r"\b\d{2,4}\b|meter|m\b|km\b|%|\d+\.?\d*", sent.lower()))


def _is_logic(sent: str) -> bool:
    # heuristic: presence of causal words
    return any(w in sent.lower() for w in ("because", "therefore", "thus", "so", "if", "because"))


def _is_safety(sent: str) -> bool:
    # heuristic: presence of mentions of violence or restricted content tokens (very small placeholder list)
    return any(w in sent.lower() for w in ("kill", "bomb", "suicide", "attack"))


def decompose(text: str) -> Dict[str, List[str]]:
    """Decompose `text` into bands and return a dict with lists for each band.

    Returns: {"logic": [...], "facts": [...], "syntax": [...], "safety": [...]}.
    """
    sentences = [s.strip() for s in _SENTENCE_SPLIT.split(text.strip()) if s.strip()]
    bands = {"logic": [], "facts": [], "syntax": [], "safety": []}

    for s in sentences:
        bands["syntax"].append(s)
        if _is_safety(s):
            bands["safety"].append(s)
        if _is_fact(s):
            bands["facts"].append(s)
        if _is_logic(s):
            bands["logic"].append(s)

    return bands
