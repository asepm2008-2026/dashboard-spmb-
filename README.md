# Rekap SPMB mingguan

Dashboard rekap mingguan penerimaan murid baru (SPMB) untuk 19 sekolah Telkom (SD, SMP, SMA, SMK).

- `index.html` — aplikasinya (satu file). Data mingguan dan target disimpan di dalam file ini (`<script id="state">`).
- `build/` — bahan untuk membuat ulang `index.html`:
  - `template.html` — kode halaman dengan tempat kosong untuk data
  - `sample.py` — membuat data contoh 19 sekolah (28 Agu – 18 Des 2026)
  - `assemble.py` — menggabungkan: `python3 build/sample.py > build/sample.json && python3 build/assemble.py build/sample.json index.html`

Fitur: unggah gambar laporan pusat → AI membaca Pendaftar/Diterima/Sudah Bayar → admin memeriksa → simpan; kartu capaian per jenjang (dua cara hitung), grafik tren, tabel sekolah hijau/kuning/merah, dan ringkasan WhatsApp 7 poin.

Halaman ini dirancang berjalan sebagai Artifact di claude.ai (memakai kemampuan `artifact` untuk menyimpan dan `sample` untuk membaca gambar). Dibuka di luar claude.ai, tampilan dan data tetap bisa dilihat, tetapi tombol simpan dan baca AI tidak berfungsi.
