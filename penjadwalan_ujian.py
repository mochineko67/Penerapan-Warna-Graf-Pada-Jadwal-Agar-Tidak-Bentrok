"""Penerapan Pewarnaan Graf pada Penjadwalan Ujian agar Tidak Bentrok.

Simpul = mata kuliah, sisi = ada mahasiswa yang mengambil kedua mata kuliah,
warna = slot ujian. Algoritma: Welsh-Powell.

Pemakaian:
    pip install networkx matplotlib
    python penjadwalan_ujian.py
"""
import matplotlib

matplotlib.use("Agg")  # simpan gambar tanpa membuka jendela
import matplotlib.pyplot as plt
import networkx as nx

# 1. Data: mata kuliah dan pasangan yang punya peserta sama (bentrok)
matkul = {
    "MD": "Matematika Diskrit",
    "KAL": "Kalkulus",
    "ALG": "Algoritma",
    "BD": "Basis Data",
    "FIS": "Fisika",
    "JAR": "Jaringan",
}
bentrok = [
    ("MD", "KAL"), ("MD", "ALG"), ("KAL", "ALG"), ("KAL", "FIS"),
    ("ALG", "BD"), ("ALG", "JAR"), ("BD", "JAR"),
]

# 2. Bangun graf
G = nx.Graph()
G.add_nodes_from(matkul)
G.add_edges_from(bentrok)

# 3. Pewarnaan Welsh-Powell: urutkan simpul dari derajat terbesar
urut = sorted(G.nodes, key=G.degree, reverse=True)
warna = {}
slot = 0
while len(warna) < len(urut):
    slot += 1
    for v in urut:
        if v not in warna and all(warna.get(u) != slot for u in G[v]):
            warna[v] = slot

# 4. Cetak jadwal
print("=== JADWAL UJIAN ===")
for s in range(1, slot + 1):
    print(f"Slot {s}:", ", ".join(matkul[v] for v in warna if warna[v] == s))
print(f"Jumlah slot minimum = {slot}")

# 5. Gambar graf berwarna
palet = {1: "#FFC9A8", 2: "#D2A8FF", 3: "#FF5FA2", 4: "#7FD1C7", 5: "#FFC857"}
nx.draw(
    G,
    pos=nx.spring_layout(G, seed=7),
    with_labels=True,
    node_color=[palet.get(warna[v], "#CCCCCC") for v in G.nodes],
    edgecolors="black",
    node_size=1400,
    font_weight="bold",
)
plt.savefig("graf.png", dpi=200, bbox_inches="tight")
print("Gambar graf disimpan sebagai graf.png")
