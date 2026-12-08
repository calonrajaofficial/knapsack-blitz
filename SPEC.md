# SPEC — 0/1 Knapsack Blitz (u-hamsyh-...-ccf0b313)

## Kontrak I/O (RULES.txt)
- Program `main.py` di root repo, Python 3.13 stdlib only, tanpa network.
- Dijalankan sekali per test: baca SATU file di `/input/<id>.in`, tulis jawaban ke `/output/<id>.out`.
- stdin ditutup, stdout tidak dibaca. Format: baris 1 `T`, tiap kasus `N W` lalu N baris `weight value`.
- Jawaban: T baris, satu nilai optimal eksak per kasus, tanpa spasi.
- Batas: 1<=T<=2000, 0<=N<=20000, <=60000 item/test, 0<=W<=1e18, 1<=w<=1e12, 0<=v<=1e9.
- Setiap kasus memenuhi >=1 dari 4 bounds (n = item usable, w<=W):
  (1) n*W <= 2.000.000 (DP kapasitas), (2) n*total-value <= 2.000.000 (DP nilai),
  (3) n <= 30 (meet-in-the-middle), (4) total weight usable <= W (semua muat).
- Skor = CPU time tercepat di antara yang lolos semua hidden test (net of null-entry
  control); entri baru hanya mengalahkan entri lama bila lebih cepat pada 95% confidence.
- Cap waktu per test 1.0-1.6 dtk (termasuk start Python ~0.05-0.25 dtk); grader ~4-5x lebih
  lambat dari laptop cepat. Repo <= 1 MiB.

## PLAN (frozen)
Per kasus, setelah filter item usable (w<=W, v>0):
1. n==0 -> 0. total-weight <= W -> total-value (shortcut bound 4).
2. Pilih metode termurah dari estimasi biaya (jumlah sel/operasi):
   - DP kapasitas bila n*W <= 2e6 (biaya n*W),
   - DP nilai bila n*total-value <= 2e6 (biaya n*total-value),
   - Meet-in-the-middle bila n <= 30 (biaya ~2^(n/2)),
   - Fallback safety net: pareto-frontier (tidak dibutuhkan bila jaminan bounds benar).
3. DP diimplementasi dengan SATU list-comprehension per item atas zip slice
   (C-speed loop, tanpa loop Python per sel):
   - kapasitas: dp[w:] = [max(a, b+v) for a,b in zip(dp[w:], dp)]
   - nilai: dp[v:] = [min(a, b+w) for a,b in zip(dp[v:], dp)], jawab = v terbesar dgn dp[v]<=W
4. MITM: enumerasi subset per belahan dgn doubling comprehension + filter w<=W,
   sort belahan kanan, prefix-max value (itertools.accumulate, C), bisect per subset kiri.
5. Parse: map(int, data.split()) sekali; output '\n'.join + trailing LF.

## Frozen scorer (QA)
- Benar: ex1/ex2/ex3/p1 sama persis dgn reference; edge (N=0, W=0, semua terlalu berat,
  value 0, exact fit, item sama, T besar) benar; 500 kasus acak kecil vs brute-force
  enumerasi semua subset -> 100% cocok.
- Cepat (lokal, target << cap agar aman di grader 4-5x): p1-practice < 0.3 dtk;
  sintetis N=150/W=8000 < 0.3 dtk; N=20000/W=60 < 0.3 dtk; N=15000 semua-muat < 0.3 dtk;
  MITM n=30 < 0.2 dtk; 1500 kasus kecil < 0.5 dtk; DP nilai N=500 v=1..4 < 0.3 dtk.
- Kit check: `node cli/makefun.mjs check --kit . --repo <repo> --worktree` -> ok:true
  (grade-local docker tidak tersedia di VM ini; pakai --driver process bila perlu).
