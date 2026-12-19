# Task Kelompok A: Validitas Kebijakan Pemberantasan Hoax (Rantai Inferensi 3 Langkah)
from pyswip import Prolog

prolog = Prolog()

# --- Rules (Premis 1, 2, 3) ---
# P1: forall x (Anonim(x) -> SulitDilacak(x))
prolog.assertz("sulit_dilacak(X) :- anonim(X)")
# P2: forall x (MenyebarkanHoax(x) -> Anonim(x))
prolog.assertz("anonim(X) :- menyebarkan_hoax(X)")
# P3: forall x (SulitDilacak(x) -> SulitDiberantas(x))
prolog.assertz("sulit_diberantas(X) :- sulit_dilacak(X)")

# --- Fakta Spesifik ---
prolog.assertz("menyebarkan_hoax(akun1)")

# --- Inferensi ---
print("Query 1: sulit_diberantas(akun1)")
print("Hasil:", bool(list(prolog.query("sulit_diberantas(akun1)"))))

print("\nQuery 2: Rantai bertahap untuk akun1")
for q in ["anonim(akun1)", "sulit_dilacak(akun1)", "sulit_diberantas(akun1)"]:
    print(f"{q} -> {bool(list(prolog.query(q)))}")

print("\nQuery 3: Siapa yang sulit diberantas?")
print("Hasil:", [d["X"] for d in prolog.query("sulit_diberantas(X)")])