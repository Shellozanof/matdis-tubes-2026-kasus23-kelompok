from collections import deque
from typing import Any, Dict, List, Optional, Tuple

from core.base_algorithm import BaseGraphAlgorithm
from core.graph_model import SpatialGraphModel


def edge_key(u: int, v: int) -> Tuple[int, int]:
    """Edge tak berarah disimpan dengan urutan (kecil, besar) supaya (u, v) == (v, u)."""
    return (u, v) if u <= v else (v, u)


class StaticKruskal(BaseGraphAlgorithm):
    """Algoritma Dasar Minimum Spanning Tree (Kruskal's Algorithm).

    Kontrak runner:
    - run(start, goal) membangun MST lalu mengembalikan (jalur di dalam MST dari start ke goal,
      total bobot MST). Daftar edge MST lengkap ada di atribut `mst_edges`.
    - handle_dynamic_event(...) mengubah bobot edge lalu MEMBANGUN ULANG MST dari nol
      (baseline statis, dipakai sebagai pembanding Subtree Repair).
    """

    SUPPORTED_EVENT_TYPES = frozenset({"DYNAMIC_EDGE_WEIGHT"})

    def __init__(self, model: SpatialGraphModel):
        super().__init__(model)
        self.parent: Dict[int, int] = {}
        self.rank: Dict[int, int] = {}
        self.mst_edges: List[Tuple[int, int, float]] = []
        self.total_cost: float = 0.0
        self.start_node: Optional[int] = None
        self.goal_node: Optional[int] = None
        self.last_change: Dict[str, Any] = {}

    # ------------------------------------------------------------------ Union-Find
    def _find(self, i):
        if self.parent[i] == i:
            return i
        self.parent[i] = self._find(self.parent[i])
        return self.parent[i]

    def _union(self, i, j):
        root_i = self._find(i)
        root_j = self._find(j)
        if root_i != root_j:
            if self.rank[root_i] < self.rank[root_j]:
                self.parent[root_i] = root_j
            elif self.rank[root_i] > self.rank[root_j]:
                self.parent[root_j] = root_i
            else:
                self.parent[root_j] = root_i
                self.rank[root_i] += 1
            return True
        return False

    # ------------------------------------------------------------------ Helper graf
    def _sorted_edges(self) -> List[Tuple[float, int, int]]:
        """Semua edge tak berarah, diurutkan naik berdasarkan (bobot, u, v) supaya hasil deterministik."""
        undirected_graph = self.graph.to_undirected()
        edges = []
        for u, v, data in undirected_graph.edges(data=True):
            a, b = edge_key(u, v)
            edges.append((float(data.get("weight", 1.0)), a, b))
        edges.sort()
        return edges

    def _weight(self, u: int, v: int) -> float:
        if self.graph.has_edge(u, v):
            return float(self.graph[u][v].get("weight", 1.0))
        return float(self.graph[v][u].get("weight", 1.0))

    def _set_weight(self, u: int, v: int, new_weight: float) -> float:
        """Update bobot di model; edge di YAML searah, jadi cek dua arah."""
        if self.graph.has_edge(u, v):
            return self.model.update_edge_weight(u, v, new_weight)
        return self.model.update_edge_weight(v, u, new_weight)

    def tree_adjacency(self) -> Dict[int, List[int]]:
        adj = {n: [] for n in self.graph.nodes()}
        for u, v, _ in self.mst_edges:
            adj[u].append(v)
            adj[v].append(u)
        return adj

    def tree_path(self, start: Optional[int], goal: Optional[int]) -> List[int]:
        """Jalur unik di dalam MST dari start ke goal (BFS)."""
        if start is None or goal is None:
            return []
        adj = self.tree_adjacency()
        prev = {start: None}
        queue = deque([start])
        while queue:
            x = queue.popleft()
            if x == goal:
                break
            for y in adj[x]:
                if y not in prev:
                    prev[y] = x
                    queue.append(y)
        if goal not in prev:
            return []
        path, cur = [], goal
        while cur is not None:
            path.append(cur)
            cur = prev[cur]
        return path[::-1]

    def mst_edge_set(self) -> set:
        return {edge_key(u, v) for u, v, _ in self.mst_edges}

    # ------------------------------------------------------------------ Kruskal
    def build_mst(self) -> Tuple[List[Tuple[int, int, float]], float]:
        mst_edges = []
        total_cost = 0.0

        self.parent = {node: node for node in self.graph.nodes()}
        self.rank = {node: 0 for node in self.graph.nodes()}

        edges = self._sorted_edges()

        self.log_step(
            event_type="INITIALIZATION",
            state_mutations={
                "total_nodes": self.graph.number_of_nodes(),
                "total_edges": len(edges),
                "sorted_edges": [[u, v, w] for w, u, v in edges],
            },
        )

        target = self.graph.number_of_nodes() - 1
        for weight, u, v in edges:
            if len(mst_edges) == target:
                break
            if self._find(u) != self._find(v):
                self._union(u, v)
                mst_edges.append((u, v, weight))
                total_cost += weight
                self.log_step(
                    event_type="EDGE_ADDED",
                    state_mutations={
                        "added_edge": [u, v],
                        "weight": weight,
                        "current_mst_count": len(mst_edges),
                        "total_cost": round(total_cost, 4),
                    },
                )
            else:
                self.log_step(
                    event_type="EDGE_REJECTED",
                    state_mutations={
                        "rejected_edge": [u, v],
                        "weight": weight,
                        "reason": "membentuk cycle (u dan v sudah satu komponen)",
                    },
                )

        if len(mst_edges) != target:
            raise ValueError("Graf tidak terhubung, MST tidak bisa dibentuk.")

        self.mst_edges = mst_edges
        self.total_cost = round(total_cost, 4)
        return self.mst_edges, self.total_cost

    def run(self, start_node: Optional[int] = None, goal_node: Optional[int] = None):
        self.start_node, self.goal_node = start_node, goal_node
        self.build_mst()
        path = self.tree_path(start_node, goal_node)
        self.log_step(
            event_type="MST_COMPLETE",
            state_mutations={
                "mst_edges": [[u, v, w] for u, v, w in self.mst_edges],
                "total_cost": self.total_cost,
                "tree_path_start_goal": path,
            },
        )
        return path, self.total_cost

    def handle_dynamic_event(self, event_data: Dict[str, Any]):
        u, v = event_data["edge"]
        new_weight = float(event_data["new_weight"])
        before = self.mst_edge_set()
        old_weight = self._set_weight(u, v, new_weight)

        self.log_step(
            event_type="EDGE_WEIGHT_UPDATED",
            state_mutations={"edge": [u, v], "old_weight": old_weight, "new_weight": new_weight},
        )

        # Baseline: hitung ulang MST dari nol.
        self.build_mst()
        after = self.mst_edge_set()
        self.last_change = {
            "removed": sorted(before - after),
            "added": sorted(after - before),
        }
        path = self.tree_path(event_data.get("start", self.start_node), event_data.get("goal", self.goal_node))
        return path, self.total_cost
