"""Test Kasus 23: Tumpahan Cairan Kimia (MST Kruskal + Subtree Repair).

Test di sini tidak menyimpan angka jawaban. Hasil program dibandingkan dengan:
1. fungsi minimum_spanning_tree dari NetworkX (pembanding independen), dan
2. Kruskal yang dihitung ulang dari nol (untuk Subtree Repair).
"""
import networkx as nx
import pytest

from algorithms.spanning_tree.static_kruskal import StaticKruskal, edge_key
from algorithms.spanning_tree.subtree_repair import SubtreeRepairMST
from cases.scenario_loader import ScenarioLoader
from config.settings import CASES_DIR
from tests.test_scaffolding import SOTAScaffoldingAuditor

CASE23 = CASES_DIR / "case_23_tumpahan_cairan_kimia.yaml"


def _load():
    loader = ScenarioLoader(CASE23)
    return loader.build_graph_model(), loader.get_execution_plan()


def _event_data(event, plan):
    return {
        "edge": tuple(event["target_edge"]),
        "new_weight": event["new_weight"],
        "start": plan["start_node"],
        "goal": plan["goal_node"],
    }


def _reference_mst(model):
    """MST pembanding dari NetworkX (independen dari code kelompok)."""
    T = nx.minimum_spanning_tree(model.nx_graph.to_undirected(), algorithm="kruskal")
    edges = {edge_key(u, v) for u, v in T.edges()}
    cost = round(sum(d["weight"] for *_, d in T.edges(data=True)), 2)
    return edges, cost


def test_graph_minimal_20_node_dan_terhubung():
    model, plan = _load()
    G = model.nx_graph
    assert G.number_of_nodes() >= 20
    assert nx.is_connected(G.to_undirected())
    assert plan["start_node"] in G and plan["goal_node"] in G


def test_kruskal_awal_sama_dengan_networkx():
    model, plan = _load()
    solver = StaticKruskal(model)
    path, cost = solver.run(plan["start_node"], plan["goal_node"])
    assert len(solver.mst_edges) == model.nx_graph.number_of_nodes() - 1
    ref_edges, ref_cost = _reference_mst(model)
    assert solver.mst_edge_set() == ref_edges
    assert cost == pytest.approx(ref_cost, abs=1e-6)
    assert path[0] == plan["start_node"] and path[-1] == plan["goal_node"]


def test_subtree_repair_sama_dengan_hitung_ulang_di_setiap_event():
    model_a, plan = _load()
    model_b, _ = _load()
    repair = SubtreeRepairMST(model_a)
    static = StaticKruskal(model_b)
    repair.run(plan["start_node"], plan["goal_node"])
    static.run(plan["start_node"], plan["goal_node"])

    for event in plan["events"]:
        _, c_repair = repair.handle_dynamic_event(_event_data(event, plan))
        _, c_static = static.handle_dynamic_event(_event_data(event, plan))
        assert repair.mst_edge_set() == static.mst_edge_set()
        assert c_repair == pytest.approx(c_static, abs=1e-6)

    ref_edges, ref_cost = _reference_mst(model_a)
    assert repair.mst_edge_set() == ref_edges
    assert repair.total_cost == pytest.approx(ref_cost, abs=1e-6)


def test_scaffolding_auditor_subtree_repair():
    auditor = SOTAScaffoldingAuditor(SubtreeRepairMST, str(CASE23))
    assert auditor.run_full_diagnostic() is True
