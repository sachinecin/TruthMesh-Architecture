"""Demo for TruthMesh minimal prototype.

Run with: python3 examples/run_demo.py
"""
from truthmesh import causal_hash, validate_causal_hash, decompose, fuse


def main():
    claim = "The Eiffel Tower is 324 meters tall."
    source_id = "wikipedia:Eiffel_Tower"
    source_text = "The Eiffel Tower is 324 meters tall."

    print("Claim:", claim)

    # Compute Causal Provenance Hash
    ch = causal_hash(claim, source_id, source_text)
    print("Computed Causal Hash:", ch)

    # Validate
    ok = validate_causal_hash(claim, source_id, source_text, ch)
    print("CPH validation:", "PASS" if ok else "FAIL")

    # Decompose
    bands = decompose(claim)
    print("SSD bands:")
    for k, v in bands.items():
        print(f"  {k}: {v}")

    # Fusion (use default threshold)
    fused = fuse(bands)
    print("Fusion locked segments:", fused["locked"])
    print("Fusion pruned segments:", fused["pruned"])
    print("Final fused text:\n", fused["final_text"])


if __name__ == "__main__":
    main()
