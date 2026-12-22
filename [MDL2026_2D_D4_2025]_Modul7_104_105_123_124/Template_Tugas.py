from pyswip import Prolog

prolog = Prolog()
prolog.consult("prolog_kb.pl")

print("=== Tugas A: Sampel Query Facts Variabel & Struktur ===")
q_rutin = [d["Objek"] for d in prolog.query("pemeriksaan_rutin(Objek, tidak_ada)")]
print(f"Lokasi tanpa pemeriksaan rutin: {q_rutin}")

q_lebar = [
    (d["Objek"], d["Lebar"])
    for d in prolog.query("lebar_akses(Objek, Lebar)")
]
print(f"Lebar akses (struktur kuantitatif): {q_lebar}")

q_celah = [
    (d["Objek"], d["Ukuran"])
    for d in prolog.query("ukuran_celah(Objek, Ukuran)")
]
print(f"Ukuran celah (struktur kuantitatif): {q_celah}")

print("\n=== Tugas B: Query Rules Inferensi Relasional ===")
r1 = [(d["Area"], d["Objek"]) for d in prolog.query("akses_kucing(Area, Objek)")]
print(f"Rule 1 - akses_kucing(Area, Objek): {r1}")

r2 = [(d["Area"], d["Objek"]) for d in prolog.query("rute_gangguan(Area, Objek)")]
print(f"Rule 2 - rute_gangguan(Area, Objek): {r2}")

r3 = [
    (d["Area"], d["Objek"], d["Penghuni"])
    for d in prolog.query("risiko_dampak(Area, Objek, Penghuni)")
]
print(f"Rule 3 - risiko_dampak(Area, Objek, Penghuni): {r3}")