from typing import Any, Dict

from core.base_algorithm import BaseGraphAlgorithm
from core.simulation_runner import RerouteResult, SimulationObserver, SimulationResult
from core.visualizer import SimpleGraphVisualizer


class ConsoleReportObserver(SimulationObserver):

    def on_initial_route(self, result: SimulationResult) -> None:
        print(f"=== RUNNING SIMULATION: {result.metadata['title']} ===")
        print(f"Algorithm: {result.algorithm_name}")
        print(f"-> Rute Awal  : {result.initial_path} (Cost: {result.initial_cost})")

    def on_reroute(self, result: SimulationResult, reroute: RerouteResult) -> None:
        print(f"\n[EVENT INJECTED] {reroute.description}")
        print(f"-> Rute Baru  : {reroute.path} (Cost: {reroute.cost})")

    def on_event_skipped(self, result: SimulationResult, event: Dict[str, Any]) -> None:
        print(
            f"\n[EVENT SKIPPED] {event.get('type')} "
            f"tidak didukung oleh {result.algorithm_name} (butuh algoritma kategori lain)."
        )


class VisualizerSnapshotObserver(SimulationObserver):

    def __init__(self, graph: Any, solver: BaseGraphAlgorithm = None, save_dir=None):
        self.visualizer = SimpleGraphVisualizer(graph)
        self.solver = solver
        self.save_dir = save_dir
        self.counter = 0

    def _mst_edges(self):
        edges = getattr(self.solver, "mst_edges", None)
        return [(u, v) for u, v, _ in edges] if edges else None

    def _save_path(self, result: SimulationResult):
        if not self.save_dir:
            return None
        self.counter += 1
        return f"{self.save_dir}/snapshot_{result.metadata['case_id']}_{self.counter:02d}.png"

    def on_initial_route(self, result: SimulationResult) -> None:
        mst = self._mst_edges()
        label = "Total bobot MST" if mst else "Rute Awal"
        self.visualizer.draw_snapshot(
            title=(
                f"Kondisi Normal - {result.metadata['title']}\n"
                f"{label}: {result.initial_cost}" + ("" if mst else f" | {result.initial_path}")
            ),
            active_path=result.initial_path,
            active_edges=mst,
            save_path=self._save_path(result),
        )

    def on_reroute(self, result: SimulationResult, reroute: RerouteResult) -> None:
        mst = self._mst_edges()
        label = "Total bobot MST" if mst else "Rute Baru"
        self.visualizer.draw_snapshot(
            title=(
                f"Event: {reroute.description}\n"
                f"{label}: {reroute.cost}" + ("" if mst else f" | {reroute.path}")
            ),
            active_path=reroute.path,
            highlighted_edge=reroute.target_edge,
            active_edges=mst,
            save_path=self._save_path(result),
        )


class MSTReportObserver(SimulationObserver):
    """Laporan konsol khusus algoritma spanning tree (Kruskal / Subtree Repair)."""

    def __init__(self, solver: BaseGraphAlgorithm):
        self.solver = solver

    def _label(self, n):
        return self.solver.model.get_node_label(n)

    def on_initial_route(self, result: SimulationResult) -> None:
        print(f"-> Edge MST awal ({len(self.solver.mst_edges)} edge):")
        for u, v, w in self.solver.mst_edges:
            print(f"     {u:>2} - {v:<2} w={w:<6} {self._label(u)} <-> {self._label(v)}")

    def on_reroute(self, result: SimulationResult, reroute: RerouteResult) -> None:
        change = getattr(self.solver, "last_change", {}) or {}
        removed, added = change.get("removed", []), change.get("added", [])
        if not removed and not added:
            print("   Struktur MST tidak berubah (cukup update bobot).")
        for e in removed:
            print(f"   [-] keluar dari MST : {list(e)}")
        for e in added:
            print(f"   [+] masuk ke MST    : {list(e)}")
        print(f"   Waktu repair: {reroute.elapsed_ms:.4f} ms")

    def on_complete(self, result: SimulationResult) -> None:
        print(f"\n-> Edge MST akhir ({len(self.solver.mst_edges)} edge), total = {self.solver.total_cost}:")
        for u, v, w in self.solver.mst_edges:
            print(f"     {u:>2} - {v:<2} w={w:<6} {self._label(u)} <-> {self._label(v)}")


class TraceExportObserver(SimulationObserver):

    def __init__(self, solver: BaseGraphAlgorithm):
        self.solver = solver

    def on_complete(self, result: SimulationResult) -> None:
        filename = f"output_{result.metadata['case_id']}.json"
        saved_path = self.solver.export_trace_json(
            filename,
            metadata={**result.metadata, "algorithm": result.algorithm_name},
        )
        print(f"\n[SUCCESS] Quantitative Trace Log exported to: {saved_path}")
