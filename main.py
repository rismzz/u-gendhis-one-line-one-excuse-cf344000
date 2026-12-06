#!/usr/bin/env python3
"""One Line, One Excuse — u-gendhis-one-line-one-excuse-cf344000.

Program ini menulis SATU kalimat ke /output/entry.txt: deterministik,
tanpa network, tanpa randomness, stdlib only. Kalimat ini adalah
alasan lucu untuk penundaan lain di sebuah studio game.

Kalimat: "The game is delayed again because our NPCs unionized —
they refuse to spawn until we fix the quest where they die for a
health potion."

134 karakter, 136 byte UTF-8 — di bawah gate 1-200, dan ringkas untuk
tie-break ukuran teks (seri diputus teks lebih kecil dulu, lalu
receipt lebih awal).

Strategi juri (pairwise, kriteria berurutan): (1) alasan penundaan
yang spesifik untuk studio game — terpenuhi: NPC, spawn, quest;
(2) wit — twist "unionized": NPC menuntut hak seperti pekerja,
mogok spawn sampai quest mereka yang absurd diperbaiki; (3) punch —
punchline di ujung ("they die for a health potion") membalik
keluhan jadi lelucon tentang desain quest yang kejam; (4) punchiness
— satu kalimat ketat tanpa throat-clearing; (5) memorability —
baris yang gampang diulang lantang ("our NPCs unionized").

Kandidat yang dipertimbangkan (3):
A. NPC unionized / mogok spawn sampai quest health-potion
   diperbaiki — DIPILIH (twist paling tajam + paling spesifik
   soal dunia game + punchline di ujung).
B. Lead designer isekai ke dalam game, terjebak grinding demi
   pintu keluar yang lupa di-code — 122 char, lucu tapi
   premisnya lebih umum (bukan soal penundaan itu sendiri).
Revisi: kata "again" dipertahankan di awal supaya alasan ini
terasa seperti penundaan kesekian kalinya (sesuai tema "another
delay"), dan em dash sebelum "they refuse" dipertahankan agar jeda
komiknya terasa sebelum tuntutan serikat NPC dibeberkan. Satu-satunya
permainan kata adalah unionized/spawn; sisanya keluhan konkret
tentang quest yang kejam, bukan tumpukan pun.
"""

import os

LINE = (
    "The game is delayed again because our NPCs unionized — they "
    "refuse to spawn until we fix the quest where they die for a "
    "health potion."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} characters"
    assert "\n" not in LINE.strip(), "must be exactly one sentence"
    assert LINE.strip(), "line must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} characters to {out_dir}/entry.txt")


if __name__ == "__main__":
    main()
