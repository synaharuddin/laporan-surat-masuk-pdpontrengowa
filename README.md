
# Laporan Surat Masuk — Seksi PD Pontren Kemenag Gowa

Aplikasi web sederhana untuk mencatat dan mengelola Laporan Surat Masuk.
- Tambah data + upload file (PDF/JPG/PNG/DOC/DOCX)
- Hapus data dan file
- PWA: bisa dipasang di Android/iPhone/Windows (Add to Home Screen)
- Database SQLite (file `laporan.db` otomatis dibuat)
- Siap dijalankan lokal (Windows/Android via Termux/PC) atau dideploy ke Render/Railway

## Cara Jalankan di Windows (Paling Mudah)
1. Ekstrak ZIP ini.
2. Klik dua kali `run_windows.bat` **(pertama kali butuh internet untuk install dependencies)**.
3. Setelah muncul tulisan `Running on http://0.0.0.0:5000`, buka browser: `http://localhost:5000`.
4. Akses dari HP di jaringan yang sama: cari IP komputer (misal `192.168.1.5`) lalu buka `http://IP:5000`.
   > Catatan: Untuk Add to Home Screen di iPhone butuh HTTPS. Di localhost normalnya tetap bisa di-install, tapi untuk akses dari HP via Wi-Fi perlu sertifikat/hosting HTTPS.

## Cara Jalankan di Linux/Mac
```bash
./run_unix.sh
# lalu buka http://localhost:5000
```

## Deploy ke Render (Gratis)
1. Buat repository Git (GitHub/GitLab).
2. Upload semua file ini.
3. Di Render: New Web Service → konek ke repo tadi.
4. Build Command: `pip install -r requirements.txt`
5. Start Command: `gunicorn -w 2 -k gthread -b 0.0.0.0:$PORT app:app`

## Struktur Data
Tabel `surat_masuk`:
- id (NOMOR URUT) — auto
- nomor_berkas
- tanggal_surat
- nomor_surat
- perihal
- nomor_petunjuk
- nomor_paket
- file_surat

## Keamanan Sederhana
- `ALLOWED_EXTENSIONS` membatasi tipe file unggahan.
- File yang namanya sama akan diubah agar tidak menimpa file lama.

## Catatan PWA
- Di Android Chrome: menu ⋮ → "Add to Home screen".
- Di iOS Safari: Share → "Add to Home Screen" (HTTPS disarankan untuk akses lewat jaringan).
- Offline: halaman dan aset dasar dicache, data dinamis tetap butuh koneksi.

Semoga bermanfaat. Bila perlu fitur edit/export Excel/login admin, tambahkan issue atau hubungi pengembang 🙂.
