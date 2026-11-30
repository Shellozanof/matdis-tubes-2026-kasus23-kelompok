from collections import deque
from typing import Any, Dict, List, Set, Tuple

from algorithms.spanning_tree.static_kruskal import StaticKruskal, edge_key


class SubtreeRepairMST(StaticKruskal):
    """MST dinamis dengan Subtree Repair.

    Fase awal tetap Kruskal (diwarisi dari StaticKruskal). Saat bobot satu edge berubah,
    MST TIDAK dihitung ulang dari nol. Yang diperbaiki hanya bagian pohon yang terdampak:

    1. Edge pohon (tree edge) bobotnya NAIK:
       potong edge itu -> pohon pecah jadi dua subtree (S dan V-S).
       Cari edge termurah yang menyeberang S <-> V-S (termasuk edge yang dipotong dengan
       bobot barunya). Edge itu dipasang sebagai pengganti (replacement edge).
       Dasarnya: cut property MST.
    2. Edge bukan pohon (non-tree edge) bobotnya TURUN:
       edge baru itu membentuk cycle dengan jalur di pohon. Kalau edge terberat di cycle
       lebih berat dari edge baru, tukar. Dasarnya: cycle property MST.
    3. Tree edge turun atau non-tree edge naik: MST tetap optimal, cukup update bobot.
    """

    SUPPORTED_EVENT_TYPES = frozenset({"DYNAMIC_EDGE_WEIGHT"})

    # ------------------------------------------------------------------ helper pohon
    def _component_without(self, root: int, cut: Tuple[int, int]) -> Set[int]:
        """Node yang masih terhubung ke `root` di pohon setelah edge `cut` dipotong (BFS)."""
        adj = self.tree_adjacency()
        cut = edge_key(*cut)
        seen = {root}
        queue = deque([root])
        while queue:
            x = queue.popleft()
            for y in adj[x]:
                if edge_key(x, y) == cut or y in seen:
                    continue
                seen.add(y)
                queue.append(y)
        return seen

    def _replace_tree_edge(self, old: Tuple[int, int], new: Tuple[int, int], new_w: float) -> None:
        old = edge_key(*old)
        self.mst_edges = [(a, b, w) for a, b, w in self.mst_edges if edge_key(a, b) != old]
        a, b = edge_key(*new)
        self.mst_edges.append((a, b, new_w))
        self.mst_edges.sort(key=lambda e: (e[2], e[0], e[1]))
        self.total_cost = round(sum(w for _, _, w in self.mst_edges), 4)

    def _refresh_tree_weight(self, u: int, v: int, new_w: float) -> None:
        k = edge_key(u, v)
        self.mst_edges = [(a, b, new_w if edge_key(a, b) == k else w) for a, b, w in self.mst_edges]
        self.mst_edges.sort(key=lambda e: (e[2], e[0], e[1]))
        self.total_cost = round(sum(w for _, _, w in self.mst_edges), 4)

    # ------------------------------------------------------------------ event
    def handle_dynamic_event(self, event_data: Dict[str, Any]):
        u, v = event_data["edge"]
        new_w = float(event_data["new_weight"])
        old_w = self._set_weight(u, v, new_w)
        k = edge_key(u, v)
        in_tree = k in self.mst_edge_set()
        removed: List[Tuple[int, int]] = []
        added: List[Tuple[int, int]] = []

        self.log_step(
            event_type="EDGE_WEIGHT_UPDATED",
            state_mutations={"edge": [u, v], "old_weight": old_w, "new_weight": new_w, "is_tree_edge": in_tree},
        )

        if in_tree and new_w > old_w:
            # Kasus 1: potong edge, cari replacement edge termurah yang menyeberang potongan.
            side_s = self._component_without(k[0], k)
            self.log_step(
                event_type="SUBTREE_CUT",
                state_mutations={
                    "cut_edge": list(k),
                    "subtree_S": sorted(side_s),
                    "subtree_V_minus_S": sorted(set(self.graph.nodes()) - side_s),
                },
            )
            candidates = []
            for w, a, b in self._sorted_edges():
                if (a in side_s) != (b in side_s):
                    candidates.append((w, a, b))
            self.log_step(
                event_type="CANDIDATE_SCAN",
                state_mutations={"crossing_edges": [[a, b, w] for w, a, b in candidates]},
            )
            best_w, a, b = candidates[0]
            if (a, b) == k:
                self._refresh_tree_weight(u, v, new_w)
                self.log_step(
                    event_type="NO_BETTER_REPLACEMENT",
                    state_mutations={"kept_edge": list(k), "weight": new_w,
                                     "reason": "edge lama dengan bobot baru tetap yang termurah di potongan"},
                )
            else:
                self._replace_tree_edge(k, (a, b), best_w)
                removed.append(k)
                added.append((a, b))
                self.log_step(
                    event_type="REPLACEMENT_EDGE",
                    state_mutations={"removed_edge": list(k), "added_edge": [a, b], "weight": best_w,
                                     "total_cost": self.total_cost},
                )

        elif (not in_tree) and new_w < old_w:
            # Kasus 2: edge baru membentuk cycle, buang edge terberat di cycle kalau lebih berat.
            cycle_path = self.tree_path(u, v)
            cycle_edges = [(self._weight(x, y), *edge_key(x, y)) for x, y in zip(cycle_path, cycle_path[1:])]
            heavy_w, x, y = max(cycle_edges)
            self.log_step(
                event_type="CYCLE_CHECK",
                state_mutations={"tree_path": cycle_path, "heaviest_edge": [x, y], "heaviest_weight": heavy_w},
            )
            if heavy_w > new_w:
                self._replace_tree_edge((x, y), k, new_w)
                removed.append((x, y))
                added.append(k)
                self.log_step(
                    event_type="REPLACEMENT_EDGE",
                    state_mutations={"removed_edge": [x, y], "added_edge": list(k), "weight": new_w,
                                     "total_cost": self.total_cost},
                )
        else:
            # Kasus 3: MST tetap optimal.
            if in_tree:
                self._refresh_tree_weight(u, v, new_w)
            self.log_step(
                event_type="NO_STRUCTURAL_CHANGE",
                state_mutations={"edge": [u, v], "is_tree_edge": in_tree, "total_cost": self.total_cost},
            )

        self.last_change = {"removed": removed, "added": added}
        path = self.tree_path(event_data.get("start", self.start_node), event_data.get("goal", self.goal_node))
        return path, self.total_cost
