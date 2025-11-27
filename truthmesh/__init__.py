"""Minimal TruthMesh prototype package.

This package contains deterministic primitives for a TruthMesh proof-of-concept.
"""

__version__ = "0.1.0"

from .cph import causal_hash, validate_causal_hash
from .ssd import decompose
from .fusion import fuse

__all__ = ["causal_hash", "validate_causal_hash", "decompose", "fuse"]
