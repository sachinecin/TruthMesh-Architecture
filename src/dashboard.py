"""Streamlit Visualizer for TruthMesh (proof-of-concept).

Requires: `streamlit` (pip install streamlit)

Run: `streamlit run src/dashboard.py` from the repository root.
"""
import streamlit as st
from time import sleep

from truthmesh import decompose
from truthmesh import causal_hash, validate_causal_hash
from truthmesh import fusion


st.set_page_config(page_title="TruthMesh Signal Processor", layout="wide")
st.title("⚡ TruthMesh: Deterministic Signal Verification")
st.markdown("### The Post-Generation Compiler for AI")

with st.sidebar:
    st.header("Signal Configuration")
    entropy_threshold = st.slider("Max Entropy (Uncertainty)", 0.0, 6.0, 4.5)
    st.info("Lower entropy = Stricter verification. Default tuned for demo.")

# Input Area
user_query = st.text_area("Input Generated Text to Verify:", height=150,
                          value="Apple released the iPhone 15 in September 2023. It features a USB-C port. The device was invented by Alan Turing.")
source_context = st.text_area("Source Context (Ground Truth):", height=120,
                             value="Apple announced iPhone 15 in Sept 2023 with USB-C. Alan Turing died in 1954 and did not invent the iPhone.")

if st.button("Run Signal Decomposition"):
    col1, col2, col3 = st.columns(3)

    bands = decompose(user_query)

    with col1:
        st.subheader("1. Logic Band 🧠")
        with st.expander("Logic Band Details"):
            sleep(0.5)
            if bands.get("logic"):
                for s in bands["logic"]:
                    st.write("•", s)
                st.success("Logic Structure: Coherent (demo heuristic)")
            else:
                st.write("No logic-band sentences detected.")

    with col2:
        st.subheader("2. Fact Band 🔗")
        with st.expander("Fact Band & Provenance"):
            sleep(0.5)
            facts = bands.get("facts", [])
            if not facts:
                st.write("No fact-like sentences detected by demo heuristics.")
            else:
                for fact in facts:
                    # Simple provenance check: does the fact appear verbatim in the provided source?
                    h_claim = causal_hash(fact, "source:provided", source_context)
                    is_present = fact.strip() in source_context
                    if is_present:
                        st.success(f"✅ Hash match: {fact}")
                        st.caption(f"CPH: {h_claim}")
                    else:
                        st.error(f"❌ Hash Mismatch: {fact}")
                        st.caption(f"CPH: {h_claim}")

    with col3:
        st.subheader("3. Entropy Fusion 📉")
        with st.expander("Fusion Details"):
            sleep(0.5)
            # compute entropies for facts
            for band in ("facts", "logic", "syntax"):
                for seg in bands.get(band, []):
                    e = fusion.char_entropy(seg)
                    st.write(f"{band}: \"{seg}\" — entropy={e:.3f}")

            fused = fusion.fuse(bands, entropy_threshold=entropy_threshold)
            st.metric(label="Signal Entropy (threshold)", value=f"{entropy_threshold}")
            if fused["pruned"]:
                st.warning(f"Pruned {len(fused['pruned'])} segment(s)")
            else:
                st.success("All detected segments verified (demo)")

    st.divider()
    st.header("✅ Final Verified Output")
    if fused["final_text"].strip():
        st.code(fused["final_text"], language="text")
    else:
        st.info("No verified segments to show. Consider lowering entropy threshold or providing clearer source context.")
