from algorithms.registry import AlgorithmRegistry
from algorithms.spanning_tree.static_kruskal import StaticKruskal
from algorithms.spanning_tree.subtree_repair import SubtreeRepairMST

AlgorithmRegistry.register("static_kruskal", StaticKruskal)
AlgorithmRegistry.register("subtree_repair", SubtreeRepairMST)
AlgorithmRegistry.register_alias("kruskal", "static_kruskal")
AlgorithmRegistry.register_alias("spanning_tree", "subtree_repair")

__all__ = ["StaticKruskal", "SubtreeRepairMST"]
