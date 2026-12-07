import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from dig006_preparatoria import (
    Description, representationally_equivalent, run_battery,
    p1_known_G1_reduction, permuted_description
)

def test_identical():
    a = Description(("A","A","B"), ("A","B"), (0,1,2))
    b = Description(("A","A","B"), ("A","B"), (0,1,2))
    assert representationally_equivalent(a,b)

def test_bijective_relabel():
    a = Description(("A","A","B"), ("A","B"), (0,1,2))
    b = Description(("X","X","Y"), ("X","Y"), (0,1,2))
    assert representationally_equivalent(a,b)

def test_reorder_and_notation():
    a = Description(("A","B","A"), ("A","B"), (0,1,2), "brackets")
    b = Description(("A","B","A"), ("A","B"), (2,1,0), "parentheses")
    assert representationally_equivalent(a,b)

def test_different_partition_survives_relabeling():
    a = Description(("A","A","B","B"), ("A","B"), (0,1,2,3))
    b = Description(("A","B","A","B"), ("A","B"), (0,1,2,3))
    assert not representationally_equivalent(a,b)

def test_p1_detects_previously_examined_parity_partition():
    assert p1_known_G1_reduction(("A","B","A","B","A","B"), tuple(range(6))) == "depth_mod_2"

def test_p1_does_not_claim_universal_independence():
    assert p1_known_G1_reduction(("A","B","B","A","A","B"), tuple(range(6))) is None

def test_p3_permutation_invariance_for_both_descriptions_in_all_cases():
    rows = run_battery()["results"]
    assert all(row["P3_reorder_invariance_verified"] for row in rows)

def test_battery_verdicts():
    results = run_battery()["results"]
    assert len(results) == 5
    assert results[0]["observed_verdict"] == "no_difference"
    assert results[1]["observed_verdict"] == "representational_artifact"
    assert results[2]["observed_verdict"] == "representational_artifact"
    assert results[3]["observed_verdict"] == "arbitrary_external_assignment_no_structural_evidence"
    assert results[4]["observed_verdict"] == "candidate_for_further_review_only"
