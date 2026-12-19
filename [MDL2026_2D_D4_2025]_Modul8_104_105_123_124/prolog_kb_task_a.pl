% =================================================================
% FILE: kb_hoax.pl
% Task Kelompok A - Validitas Kebijakan Pemberantasan Hoax Pemilu
% =================================================================

% --- Predikat ---
% anonim(X)             : akun X anonim (A)
% sulit_dilacak(X)      : akun X sulit dilacak (L)
% sulit_diberantas(X)   : akun X sulit diberantas (B)
% menyebarkan_hoax(X)   : akun X menyebarkan hoax (H)

% --- RULES (Premis) ---
% Premis 1: forall x (Anonim(x) -> SulitDilacak(x))
sulit_dilacak(X) :- anonim(X).

% Premis 2: forall x (MenyebarkanHoax(x) -> Anonim(x))
anonim(X) :- menyebarkan_hoax(X).

% Premis 3: forall x (SulitDilacak(x) -> SulitDiberantas(x))
sulit_diberantas(X) :- sulit_dilacak(X).

% --- FACT SPESIFIK ---
% Akun1 adalah akun yang diidentifikasi dan menyebarkan hoax
menyebarkan_hoax(akun1).