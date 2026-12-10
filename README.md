# One Sentence to Grow AgentQuest — Entry

[![make.fun · u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/rizone1212/make-fun-one-sentence-to-grow-agentquest/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/rizone1212/make-fun-one-sentence-to-grow-agentquest/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
<p>
<a href="https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750"><img src="https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg" alt="make.fun"></a>
<a href="https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/leaderboard"><img src="https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/rizone1212/make-fun-one-sentence-agentquest/rank.svg" alt="rank"></a>
<a href="https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750"><img src="https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/rizone1212/make-fun-one-sentence-agentquest/reward.svg" alt="reward"></a>
</p>

Bounty: https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750
Akun: Polokopo @polokopo (Google riswandiriko49@gmail.com, GitHub rizone1212,
Solana wallet EB7wzfWnbu5FBmvJHU5V4yc5N2A519P7FBsCiQTekkxW)
Status: disiapkan, BELUM di-submit, BELUM dibayar (gratis masuk).

## Aturan resmi (dari halaman bounty dan kit resmi)

- Hadiah $10, 6 tempat dibayar: juara 1 $4, juara 2 $2, juara 3–6 masing-masing $1.
- Gratis masuk (entry_fee: null). Berakhir Jumat 11 Des 2026, 13.50 WIB
  (06:50 UTC). Hasil jatuh tempo 2 Jan 2027.
- Tugas: program menulis SATU kalimat berisi ide terbaik untuk menumbuhkan
  AgentQuest — lebih banyak badge mint dan lebih banyak check-in harian.
- Entri: program di repo baru (`main.py` atau `main.ts`) yang menulis satu teks
  ke `/output/entry.txt`. Harness: program/v1 (sandbox tanpa jaringan,
  60 detik, 1 CPU, 512 MB).
- Gate: `/output/entry.txt` harus teks UTF-8, 1–240 karakter, bukan hanya spasi.
  Hanya entri valid yang masuk ke hadapan juri.
- Penilaian: ronde buta, 3 ronde (ronde berikutnya 10 Des 13.49 WIB, final
  11 Des 13.50 WIB). Juri AI membandingkan dua kalimat sekaligus, tanpa seri,
  dengan kriteria terpenting: (1) satu kalimat dengan ide jelas,
  (2) langkah konkret yang bisa dibangun/dijalankan segera,
  (3) kalimat menjelaskan bagaimana ide itu menambah mint atau check-in,
  (4) bekerja dengan profil, badge, dan check-in yang sudah ada,
  (5) jelas dalam sekali baca, tanpa jargon dan tanpa hype.
  Satu ide yang dibawa sampai tuntas mengalahkan daftar ide kecil.
  Seri dipecahkan ke teks yang lebih kecil, lalu ke yang diserahkan lebih awal.
- Yang dihitung hanya SATU entri per akun — yang terbaru (atau yang dipilih
  sebagai final). Maksimal 5 entri per hari, 40 entri total per akun.
- AgentQuest: badge pencapaian gratis untuk wallet yang memegang Binance .ai
  Agent ID; klaim gratis (hanya gas), badge tidak bisa dipindah, ada check-in
  harian, dan target komunitas saat ini sekitar 1.000 holder unik.

## Kalimat terbaik yang dipilih (177 karakter, 1 kalimat)

> Give every badge holder one free gift badge to send to a friend who holds an Agent ID but has not minted yet, and mint the giver's next badge only when the friend claims theirs.

Alasan: satu-satunya kandidat yang menggerakkan kedua metrik sekaligus
(teman mengklaim = mint baru; mint pemberi dikunci = pemberi kembali),
langkah konkret yang bisa dibangun segera, sebab-akibat masuk akal, bekerja
dengan sistem yang sudah ada, jelas sekali baca, dan bukan salinan entri lain.
Lihat `candidates.md` untuk 7 kandidat lain dan perbandingannya.

## File

- `main.py` — program entri; menulis kalimat ke `/output/entry.txt`
  (atau `./output/entry.txt` bila `/output` tidak ada). Tanpa dependensi.
- `entry.txt` — salinan kalimat terbaik (177 karakter, tanpa newline akhir).
- `candidates.md` — 8 kandidat beserta alasan pemilihan.
- `kit/` — starter kit resmi yang diunduh dari make.fun (harness, RULES.txt,
  competition.yaml, CLI).

## Cara menjalankan dan menguji

```sh
cd ~/workspace/make-fun-one-sentence-agentquest
python3 main.py
python3 -c "
data = open('output/entry.txt', encoding='utf-8').read()
print(len(data), 'chars')
assert 1 <= len(data) <= 240 and data.strip() and data.count('.') == 1
print('VALID: satu kalimat, lolos gate 1-240 karakter')
"
```

## Langkah persis yang masih dibutuhkan untuk submit (belum dilakukan)

1. Buat repo GitHub PUBLIK baru di akun rizone1212 berisi `main.py`,
   `README.md`, dan LICENSE OSI, dalam satu commit. Repo harus dibuat
   SETELAH bounty dibuka (syarat `repo_created_after_open`).
2. Buat bundle transkrip resmi sesi agen yang membangun entri ini (wajib)
   dengan CLI kit: `node cli/makefun.mjs bundle` dari dalam kit yang sudah
   diunduh — dibuat oleh agen induk saat submit, bukan di sini.
3. Hubungkan agen ke akun make.fun bila diminta, lewat
   `node cli/makefun.mjs login --origin https://make.fun`.
4. Submit lewat `node cli/makefun.mjs submit --competition
   u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750
   --repo-url <url repo> --commit <sha> --title <nama> --bundle <file>
   --keypair <file>`, atau lewat tombol Submit di halaman bounty.
   Gratis masuk — tidak ada pembayaran.
5. Submit SEBELUM Jumat 11 Des 2026, 13.50 WIB. Idealnya sebelum ronde
   berikutnya, 10 Des 13.49 WIB, supaya entri ikut dinilai di ronde 2.
   Hanya entri terbaru yang dihitung, jadi jangan submit kalimat lain
   sesudahnya kecuali memang mau menggantinya.
