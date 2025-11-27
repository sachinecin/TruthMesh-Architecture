# TruthMesh-Architecture
TruthMesh is a new architectural paradigm that shifts the focus from "Generative AI" to "Verified Intelligence." It replaces the probabilistic Judge LLM with a deterministic mesh of signal verifiers.

This repository contains a design document, a minimal Python prototype, a Streamlit visualizer demo, and a small benchmark script to illustrate why deterministic signal checks can be faster and cheaper than LLM-as-a-judge approaches.

Quick links
- `docs/architecture.md` — design and mermaid causal graph
- `src/dashboard.py` — Streamlit visualizer (run with `streamlit run src/dashboard.py`)
- `examples/run_demo.py` — small CLI demo
- `benchmark/compare_judge.py` — simulated benchmark comparing approaches

How to run the demo (quick)
```bash
PYTHONPATH=. python3 examples/run_demo.py
```

How to run the visualizer
```bash
pip install streamlit
streamlit run src/dashboard.py
```

See `CITATION.cff` for a citation entry and `docs/architecture.md` for the full design.
