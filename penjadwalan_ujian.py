from itertools import combinations
import matplotlib.pyplot as plt
import networkx as nx

matkul = {
    "MD": "Matematika Diskrit",
    "KAL": "Kalkulus",
    "ALG": "Algoritma",
    "BD": "Basis Data",
    "FIS": "Fisika",
    "JAR": "Jaringan",
}

peserta_matkul = {
    "MD": {"Mhs1", "Mhs2"},
    "KAL": {"Mhs1", "Mhs3"},
    "ALG": {"Mhs1", "Mhs2", "Mhs4"},
    "BD": {"Mhs4", "Mhs5"},
    "FIS": {"Mhs3"},
    "JAR": {"Mhs4", "Mhs5"},
}

kode_list = list(matkul.keys())
print("=== DAFTAR MATA KULIAH ===")
for idx, kode in enumerate(kode_list, start=1):
  print(f"{idx}. [{kode}] {matkul[kode]}")

# Validasi input: tidak boleh ada angka di luar daftar (1..N) atau teks sembarang
ditandai = set()
while True:
  pilihan_raw = input(
      f"\nMasukkan nomor mata kuliah (1-{len(kode_list)}) yang ingin ditandai"
      " (pisahkan koma, misal 1,3; Enter jika kosong): "
  ).strip()

  # Izinkan kosong jika tidak ingin menandai mata kuliah apa pun
  if pilihan_raw == "":
    break

  items = [x.strip() for x in pilihan_raw.split(",")]
  input_valid = True
  sementara = set()

  for item in items:
    if not item.isdigit():
      print(
          f"Input '{item}' tidak valid! Masukkan hanya angka antara 1 sampai"
          f" {len(kode_list)}."
      )
      input_valid = False
      break

    nomor = int(item)
    if nomor < 1 or nomor > len(kode_list):
      print(
          f"Angka {nomor} tidak ada di daftar! Pilih hanya angka 1 sampai"
          f" {len(kode_list)}."
      )
      input_valid = False
      break

    sementara.add(kode_list[nomor - 1])

  if input_valid:
    ditandai = sementara
    break

# Bangun graf dari peserta mata kuliah
G = nx.Graph()
G.add_nodes_from(kode_list)
for u, v in combinations(kode_list, 2):
  if peserta_matkul[u] & peserta_matkul[v]:
    G.add_edge(u, v)

# Urutkan derajat terbesar & warnai (k = 1, 2, ...)
urut = sorted(G.nodes, key=lambda x: G.degree(x), reverse=True)
warna = {}
k = 1
while len(warna) < len(urut):
  simpul_awal = next(v for v in urut if v not in warna)
  warna[simpul_awal] = k
  while True:
    kandidat = [
        v
        for v in urut
        if v not in warna
        and not any(warna.get(tetangga) == k for tetangga in G.neighbors(v))
    ]
    if not kandidat:
      break
    warna[kandidat[0]] = k
  if len(warna) < len(urut):
    k += 1

# Cetak jadwal
print("\n=== JADWAL UJIAN ===")
for sesi in range(1, k + 1):
  items_sesi = [
      (f"★ {matkul[v]} [DITANDAI]" if v in ditandai else matkul[v])
      for v in urut
      if warna.get(v) == sesi
  ]
  print(f"Warna {sesi} = Sesi Ujian ke-{sesi}: {', '.join(items_sesi)}")

# Posisi simpul menyerupai tata letak pada gambar contoh
pos = {
    "MD": (-1.5, -0.4),
    "KAL": (-0.7, 0.8),
    "FIS": (0.6, 1.2),
    "ALG": (0.1, -0.4),
    "BD": (1.1, 0.4),
    "JAR": (1.1, -0.8),
}

# Warna isi simpul berdasarkan slot (k)
slot_colors = {
    1: "#FFCC99",  # persik
    2: "#C7A6F5",  # ungu muda
    3: "#FF5C93",  # pink
}
node_fill = [slot_colors.get(warna[v], "#DDDDDD") for v in G.nodes]

# Ubah ketebalan & warna garis tepi simpul jika ditandai
node_edge_colors = ["#00E5FF" if v in ditandai else "#221122" for v in G.nodes]
node_line_widths = [4.5 if v in ditandai else 2.5 for v in G.nodes]

# Ubah garis sisi (edge) jika salah satu ujungnya ditandai
edge_colors = [
    "#00B8D4" if (u in ditandai or v in ditandai) else "#221122"
    for u, v in G.edges
]
edge_widths = [
    4.0 if (u in ditandai or v in ditandai) else 2.5 for u, v in G.edges
]

plt.figure(figsize=(7, 4.8))
nx.draw_networkx_edges(
    G, pos, edge_color=edge_colors, width=edge_widths, alpha=0.95
)
nx.draw_networkx_nodes(
    G,
    pos,
    node_color=node_fill,
    node_size=2200,
    edgecolors=node_edge_colors,
    linewidths=node_line_widths,
)
nx.draw_networkx_labels(
    G, pos, font_size=12, font_weight="bold", font_color="#1A1A1A"
)

plt.axis("off")
plt.tight_layout()
plt.savefig("graf.png", dpi=200)
plt.show()
