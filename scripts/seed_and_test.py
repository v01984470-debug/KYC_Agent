"""Seed demo cases and run offline deterministic agent tests."""
import importlib.util
import json
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "data"))


def load_notebook_module():
    """Execute notebook code cells (except pip/launch) into a module namespace."""
    import json as _json

    nb = _json.loads((ROOT / "verifyiq.ipynb").read_text(encoding="utf-8"))
    ns = {"__name__": "verifyiq_test"}
    skip_markers = ("!pip install", "demo.launch(")
    for i, cell in enumerate(nb["cells"]):
        if cell["cell_type"] != "code":
            continue
        src = "".join(cell["source"])
        if any(m in src for m in skip_markers):
            continue
        exec(compile(src, f"verifyiq_cell_{i}", "exec"), ns)
    return ns


def test_screening(ns):
    profile = ns["CustomerProfile"](
        full_name="Andrei Nikolaevich Petrov",
        date_of_birth="1978-11-22",
        nationality="Russia",
        occupation="Import/Export Manager",
    )
    case = ns["Case"](customer_name=profile.full_name, customer_profile=profile)
    case = ns["screening_agent"]._safe_run(case)
    pep = [m for m in case.screening_matches if m.list_type == "PEP"]
    assert pep, "Expected PEP potential match for Andrei Petrov scenario"
    print(f"PEP screening OK: top match {pep[0].matched_name} ({pep[0].similarity_score}%)")


def test_risk_decision(ns):
    case = ns["load_case"]("CASE_DEMO_001")
    assert case and case.decision.recommendation == "APPROVE"
    case2 = ns["load_case"]("CASE_DEMO_002")
    assert case2 and case2.decision.recommendation == "REVIEW"
    case3 = ns["load_case"]("CASE_DEMO_003")
    assert case3 and case3.decision.recommendation == "ESCALATE"
    print("Demo case decisions OK: APPROVE / REVIEW / ESCALATE")


def test_storage_roundtrip(ns):
    case = ns["Case"](case_number="CASE_TEST", customer_name="Test User")
    ns["save_case"](case)
    loaded = ns["load_case"](case.case_id)
    assert loaded.customer_name == "Test User"
    print("Storage round-trip OK")


def main():
    print("Loading notebook modules...")
    ns = load_notebook_module()

    print("Seeding demo cases...")
    ns["_seed_demo_cases"]()
    cases = list((ROOT / "data" / "cases").glob("CASE_*.json"))
    print(f"Cases on disk: {len(cases)}")

    test_storage_roundtrip(ns)
    test_risk_decision(ns)
    test_screening(ns)
    print("All offline tests passed.")


if __name__ == "__main__":
    main()
