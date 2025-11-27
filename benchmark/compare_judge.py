"""Benchmark: TruthMesh vs LLM-as-a-Judge (simulated)

This is a lightweight, explainable benchmark that simulates latency and cost
differences between a probabilistic LLM judge and a deterministic TruthMesh
pipeline. Replace simulation with real calls for production benchmarking.
"""
import time


def run_legacy_judge(text: str):
    start = time.time()
    # Simulating a GPT-4 call asking "Rate this text 1-5"
    # Cost: High (Input tokens + Output tokens)
    # Latency: High
    time.sleep(0.3)  # simulate network + model
    return {"score": 0.8, "time": time.time() - start, "cost": 0.03}


def run_truthmesh(text: str):
    start = time.time()
    # Simulating TruthMesh Signal Check
    # Cost: Low (embedding lookup + CPU hash)
    # Latency: Low (parallelizable)
    time.sleep(0.05)  # simulate fast deterministic checks
    return {"score": 0.2, "time": time.time() - start, "cost": 0.001}


def compare(n=10):
    legacy_times = []
    tm_times = []
    legacy_cost = 0.0
    tm_cost = 0.0

    for i in range(n):
        legacy = run_legacy_judge("sample")
        tm = run_truthmesh("sample")
        legacy_times.append(legacy["time"]) 
        tm_times.append(tm["time"])
        legacy_cost += legacy["cost"]
        tm_cost += tm["cost"]

    avg_legacy = sum(legacy_times) / n
    avg_tm = sum(tm_times) / n

    print("TruthMesh Benchmark")
    print("-" * 40)
    print(f"Scenario: Detecting Fluent Hallucination (n={n})")
    print(f"Legacy Judge Avg Latency: {avg_legacy:.3f}s | Total Cost: ${legacy_cost:.3f}")
    print(f"TruthMesh Avg Latency: {avg_tm:.3f}s | Total Cost: ${tm_cost:.3f}")
    if avg_tm > 0:
        print(f"Speedup: {avg_legacy/avg_tm:.1f}x faster")
    if tm_cost > 0:
        print(f"Cost Ratio: {legacy_cost/tm_cost:.1f}x more expensive")


if __name__ == "__main__":
    compare(20)
