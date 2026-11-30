from algorithms.registry import AlgorithmRegistry
from algorithms.spanning_tree.static_kruskal import StaticKruskal

AlgorithmRegistry.register("static_kruskal", StaticKruskal)
AlgorithmRegistry.register_alias("kruskal", "static_kruskal")

__all__ = ["StaticKruskal"]
