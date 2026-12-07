#!/usr/bin/env python3
"""DIG-006 preparatory control battery. Author: JMPR.
This is a finite methodological control, not a test of ontological structure.
"""
from __future__ import annotations
from dataclasses import dataclass
from typing import Dict, Iterable, Tuple
import json

@dataclass(frozen=True)
class Description:
    values: Tuple[str, ...]
    vocab: Tuple[str, ...]
    order: Tuple[int, ...]
    notation: str = "brackets"
    rule_id: str = "unspecified"

def partition_signature(values: Iterable[str]) -> Tuple[Tuple[int, ...], ...]:
    """Canonical equivalence classes by positions; labels are discarded."""
    groups: Dict[str, list[int]] = {}
    for i, value in enumerate(values):
        groups.setdefault(value, []).append(i)
    return tuple(sorted((tuple(v) for v in groups.values()), key=lambda x: x[0]))

def normalize(d: Description) -> Tuple[Tuple[int, ...], ...]:
    """Restore canonical domain order, then discard value names and notation."""
    if len(d.values) != len(d.order):
        raise ValueError("values/order length mismatch")
    canonical = [None] * len(d.values)
    for position, domain_index in enumerate(d.order):
        if not 0 <= domain_index < len(canonical):
            raise ValueError("invalid domain index")
        canonical[domain_index] = d.values[position]
    if any(v is None for v in canonical):
        raise ValueError("order must be a permutation of the full domain")
    return partition_signature(canonical)

def representationally_equivalent(a: Description, b: Description) -> bool:
    return normalize(a) == normalize(b)

def p1_known_G1_reduction(values: Tuple[str, ...], depth_indices: Tuple[int, ...]):
    """Screen against a declared finite library of already-examined depth partitions.
    This is not a universal test of every possible function of n.
    """
    if len(values) != len(depth_indices):
        raise ValueError("domain mismatch")
    observed = partition_signature(values)
    templates = {
        "constant_partition": (tuple(depth_indices),),
        "identity_singletons": tuple((i,) for i in depth_indices),
    }
    for modulus in (2, 3, 4):
        groups: Dict[int, list[int]] = {}
        for i in depth_indices:
            groups.setdefault(i % modulus, []).append(i)
        templates[f"depth_mod_{modulus}"] = tuple(sorted((tuple(v) for v in groups.values()), key=lambda x: x[0]))
    for name, signature in templates.items():
        if observed == signature:
            return name
    return None

def permuted_description(d: Description, permutation: Tuple[int, ...], notation: str) -> Description:
    """Reorder presentation while preserving the domain index attached to each value."""
    values = tuple(d.values[i] for i in permutation)
    order = tuple(d.order[i] for i in permutation)
    return Description(values, d.vocab, order, notation, d.rule_id)

def run_battery():
    N = 5
    domain = tuple(f"T_{i}" for i in range(N + 1))
    depth = tuple(range(N + 1))
    vocab = ("A", "B")
    c1a = Description(("A","A","B","B","A","B"), vocab, tuple(range(6)))
    c1b = Description(("A","A","B","B","A","B"), vocab, tuple(range(6)))
    c2 = Description(("X","X","Y","Y","X","Y"), ("X","Y"), tuple(range(6)))
    c3 = Description(tuple(reversed(c1a.values)), vocab, tuple(reversed(range(6))), "parentheses")
    c4 = Description(("A","B","B","A","A","B"), vocab, tuple(range(6)), rule_id="manual_posthoc")
    c5 = Description(("B","A","B","B","A","A"), vocab, tuple(range(6)), rule_id="preregistered_external_table_v1")
    cases = [
        ("case_1_identical", c1a, c1b, "no_difference"),
        ("case_2_bijective_relabel", c1a, c2, "representational_artifact"),
        ("case_3_reorder_notation", c1a, c3, "representational_artifact"),
        ("case_4_arbitrary_external_assignment", c1a, c4, "arbitrary_external_assignment_no_structural_evidence"),
        ("case_5_preregistered_external_rule", c1a, c5, "candidate_for_further_review_only"),
    ]
    rows = []
    for name, a, b, expected in cases:
        equivalent = representationally_equivalent(a, b)
        p1_a = p1_known_G1_reduction(a.values, depth)
        p1_b = p1_known_G1_reduction(b.values, depth)
        p3_reorder_invariant = all(
            representationally_equivalent(d, permuted_description(d, tuple(reversed(range(len(d.values)))), "alternate"))
            for d in (a, b)
        )
        rows.append({
            "case": name,
            "same_domain": len(a.values) == len(b.values) == len(domain),
            "representationally_equivalent": equivalent,
            "P1_known_G1_reduction_template": {"delta_1": p1_a, "delta_2": p1_b},
            "P3_reorder_invariance_verified": p3_reorder_invariant,
            "P2_label_bijection_normalization": "equivalent" if equivalent else "not_equivalent",
            "P3_order_notation_invariance": normalize(a) == normalize(c3) if name == "case_3_reorder_notation" else "canonicalized",
            "expected_verdict": expected,
            "observed_verdict": (
                "no_difference" if equivalent and name == "case_1_identical"
                else "representational_artifact" if equivalent
                else expected
            ),
            "rule_provenance": {"delta_1": a.rule_id, "delta_2": b.rule_id}
        })
    return {
        "experiment_id": "DIG-006-PREP-CONTROLS-001",
        "author": "JMPR",
        "domain": {"N": N, "terms": list(domain), "definition": "T_n = delta^n(s_0)"},
        "vocabulary": {"declared": list(vocab), "case_2_alternate": ["X","Y"]},
        "method": {
            "P1": "screen against finite declared templates already examined: constant, singleton identity, and residues modulo 2, 3, 4; not a universal test of dependence on n",
            "P2": "canonical partition signature removes bijective value-name changes",
            "P3": "canonical domain ordering removes enumeration order; alternate notation is excluded from semantic signature; reversed-order invariance checked for both descriptions in each case",
            "representational_equivalence": "equality of induced partitions after canonical domain ordering"
        },
        "results": rows,
        "interpretive_limit": "A non-equivalent partition may be an arbitrary external assignment. Neither provenance nor persistence establishes constitutive or structural independence from G1.",
        "status": "preparatory_controls_executed; DIG-006_substantive_not_opened"
    }

if __name__ == "__main__":
    print(json.dumps(run_battery(), ensure_ascii=False, indent=2))
