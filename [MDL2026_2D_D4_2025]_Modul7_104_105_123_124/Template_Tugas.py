from pyswip import Prolog

prolog = Prolog()
prolog.consult("prolog_kb.pl")

print("=== Tugas A: Sampel Query Facts Variabel & Struktur ===")
q_var = [d["Lokasi"] for d in prolog.query("pemeriksaan_rutin(Lokasi, tidak_ada)")]
print("Lokasi tanpa pemeriksaan rutin:", q_var)

q_struct = [d["Rongga"] for d in prolog.query("kondisi_rongga_plafon(Rongga, lebar_akses(sempit), _)")]
print("Rongga plafon dengan akses sempit:", q_struct)

print("\n=== Tugas B: Query Rules Inferensi Relasional ===")
q_r1 = [(d["X"], d["Y"]) for d in prolog.query("potensi_akses_hewan(X, Y)")]
print("Rule 1 - potensi_akses_hewan(X, Y):", q_r1)

q_r2 = [(d["X"], d["Y"]) for d in prolog.query("risiko_masuk_plafon(X, Y)")]
print("Rule 2 - risiko_masuk_plafon(X, Y):", q_r2)

q_r3 = [(d["X"], d["Y"]) for d in prolog.query("terjebak_terlambat_disadari(X, Y)")]
print("Rule 3 - terjebak_terlambat_disadari(X, Y):", q_r3)