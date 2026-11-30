import matplotlib.pyplot as plt
import networkx as nx


class SimpleGraphVisualizer:

    def __init__(self, graph: nx.DiGraph):
        self.graph = graph
        # Ambil posisi node dari attribute 'pos' di YAML
        self.pos = nx.get_node_attributes(graph, "pos")
        # Jika pos tidak didefinisikan, gunakan spring layout otomatis
        if not self.pos:
            self.pos = nx.spring_layout(graph)

    def draw_snapshot(
        self, title: str, active_path=None, highlighted_edge=None,
        active_edges=None, save_path=None,
    ):
        """Menggambar snapshot kondisi graf saat ini.

        active_edges : daftar edge (u, v) yang di-highlight hijau (dipakai untuk MST).
        save_path    : kalau diisi, gambar disimpan ke file PNG.
        """
        if active_edges:
            self._draw_mst_snapshot(title, active_edges, highlighted_edge, save_path)
            return

        big = self.graph.number_of_nodes() > 10
        plt.figure(figsize=(14, 9) if big else (8, 5))
        plt.title(title, fontsize=12, fontweight="bold")

        # 1. Gambar Semua Node
        nx.draw_networkx_nodes(
            self.graph,
            self.pos,
            node_size=700,
            node_color="lightblue",
            edgecolors="black",
        )

        # Label Nama Node (misal: "0: Pos Damkar")
        node_labels = {
            node: f"{node}\n({data.get('label', '')})"
            for node, data in self.graph.nodes(data=True)
        }
        nx.draw_networkx_labels(
            self.graph, self.pos, labels=node_labels, font_size=8
        )

        # 2. Gambar Semua Edge (Default: Hitam/Abu-abu)
        nx.draw_networkx_edges(
            self.graph,
            self.pos,
            edgelist=self.graph.edges(),
            edge_color="gray",
            arrows=True,
            arrowsize=15,
        )

        # Label Bobot Edge (Jarak/Waktu)
        edge_labels = nx.get_edge_attributes(self.graph, "weight")
        nx.draw_networkx_edge_labels(
            self.graph, self.pos, edge_labels=edge_labels, font_size=9
        )

        # 3. Highlight Edge Khusus (Misal: Edge yang tersumbat kerumunan -> Merah Tebal)
        if highlighted_edge:
            nx.draw_networkx_edges(
                self.graph,
                self.pos,
                edgelist=[highlighted_edge],
                edge_color="red",
                width=3,
                arrows=True,
                arrowsize=20,
            )

        # 4a. Highlight edge MST (Warna Hijau Tebal)
        if active_edges:
            nx.draw_networkx_edges(
                self.graph,
                self.pos,
                edgelist=[e for e in active_edges if self.graph.has_edge(*e)]
                + [(v, u) for u, v in active_edges if not self.graph.has_edge(u, v)],
                edge_color="green",
                width=4,
                arrows=False,
            )

        # 4b. Highlight Rute Hasil Algoritma (Warna Hijau Tebal)
        elif active_path and len(active_path) > 1:
            path_edges = list(zip(active_path[:-1], active_path[1:]))
            nx.draw_networkx_edges(
                self.graph,
                self.pos,
                edgelist=path_edges,
                edge_color="green",
                width=4,
                arrows=True,
                arrowsize=20,
            )

        plt.axis("off")
        plt.tight_layout()
        if save_path:
            plt.savefig(save_path, dpi=150)
        if plt.get_backend().lower() != "agg":
            plt.show()
        plt.close()

    def _draw_mst_snapshot(self, title, active_edges, highlighted_edge=None, save_path=None):
        """Tampilan khusus MST: rapi untuk graph besar.

        - Graph digambar tak berarah (tanpa panah), edge biasa abu-abu tipis.
        - Edge MST hijau tebal beserta bobotnya, edge yang berubah merah putus-putus.
        - Di dalam node hanya nomor id; nama lengkap node ada di daftar sebelah kanan.
        """
        G = self.graph.to_undirected()
        mst = [tuple(e) for e in active_edges]
        fig = plt.figure(figsize=(16, 9.5))
        ax = fig.add_axes([0.01, 0.02, 0.70, 0.88])
        side = fig.add_axes([0.72, 0.02, 0.27, 0.88])
        side.axis("off")
        fig.suptitle(title, fontsize=13, fontweight="bold")

        # 1. Semua edge (tipis, abu-abu)
        nx.draw_networkx_edges(G, self.pos, ax=ax, edge_color="#C8C8C8", width=1.2)
        # 2. Edge MST (hijau tebal)
        nx.draw_networkx_edges(G, self.pos, ax=ax, edgelist=mst, edge_color="#1E8449", width=4)
        # 3. Edge yang berubah di event ini (merah putus-putus)
        if highlighted_edge:
            nx.draw_networkx_edges(
                G, self.pos, ax=ax, edgelist=[tuple(highlighted_edge)],
                edge_color="#C0392B", width=3, style="dashed",
            )

        # 4. Node: nomor id di dalam lingkaran, kode N-x di bawahnya
        nx.draw_networkx_nodes(G, self.pos, ax=ax, node_size=520, node_color="#D6EAF8", edgecolors="black")
        nx.draw_networkx_labels(G, self.pos, ax=ax, labels={n: n for n in G.nodes()}, font_size=9, font_weight="bold")
        for n, (x, y) in self.pos.items():
            code = str(G.nodes[n].get("label", "")).split(" ")[0]
            ax.text(x, y - 0.42, code, fontsize=8, ha="center", va="top", color="#333333",
                    bbox=dict(boxstyle="round,pad=0.1", fc="white", ec="none", alpha=0.85))

        # 5. Bobot hanya untuk edge MST dan edge yang berubah
        shown = set(mst) | ({tuple(highlighted_edge)} if highlighted_edge else set())
        labels = {e: f"{G.edges[e]['weight']:g}" for e in shown if G.has_edge(*e)}
        nx.draw_networkx_edge_labels(
            G, self.pos, ax=ax, edge_labels=labels, font_size=8,
            bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="#999999", lw=0.5),
        )
        ax.axis("off")
        ax.margins(0.05)

        # 6. Daftar nama node dan keterangan warna di sebelah kanan
        lines = [f"{n:>2}  {G.nodes[n].get('label', '')}" for n in sorted(G.nodes())]
        side.text(0.0, 1.0, "Daftar node", fontsize=10, fontweight="bold", va="top")
        side.text(0.0, 0.96, "\n".join(lines), fontsize=8.5, va="top", family="monospace")
        side.plot([0.0, 0.08], [0.17, 0.17], color="#1E8449", lw=4)
        side.text(0.10, 0.17, "edge MST (angka = bobot)", fontsize=9, va="center")
        side.plot([0.0, 0.08], [0.12, 0.12], color="#C8C8C8", lw=1.5)
        side.text(0.10, 0.12, "edge lain (tidak dipakai MST)", fontsize=9, va="center")
        if highlighted_edge:
            side.plot([0.0, 0.08], [0.07, 0.07], color="#C0392B", lw=3, ls="--")
            side.text(0.10, 0.07, "edge yang bobotnya berubah di event ini", fontsize=9, va="center")
        side.set_xlim(0, 1)
        side.set_ylim(0, 1)

        if save_path:
            fig.savefig(save_path, dpi=150)
        if plt.get_backend().lower() != "agg":
            plt.show()
        plt.close(fig)
