# Smart Campus Remote (Flask)

## Deskripsi Singkat
Aplikasi web **Smart Campus Remote** mengubah smartphone menjadi remote untuk **membuka aplikasi** di laptop Windows yang menjalankan server Flask.

> Smartphone harus berada pada **WiFi yang sama** dengan laptop server.

---

## Struktur Project (sesuai permintaan)
- `app.py`
- `templates/index.html`
- `static/style.css`
- `static/script.js`

---

## Persiapan
Pastikan Python sudah terinstall.

### Install dependency
Jalankan di folder project ini (`SmartCampusRemote`).

```bash
pip install flask
```

---

## Menjalankan di Windows (pakai VS Code)
1. Buka **VS Code**.
2. Pilih **File → Open Folder…** lalu buka folder:
   - `d:/FILE BANG RAY/Bel/SmartCampusRemote`
3. Buka terminal di VS Code (**Terminal → New Terminal**).
4. Jalankan:

```bash
python app.py
```

5. Setelah server jalan, buka URL berikut dari browser (misalnya di HP):

   - `http://IP_LOKAL_LAPTOP:5000`

   Contoh:
   - `http://192.168.1.10:5000`

---

## Cara mendapatkan IP Lokal Laptop
Di Windows:
1. Buka **Command Prompt**
2. Ketik:

```bash
ipconfig
```

3. Cari **IPv4 Address** (mis. `192.168.x.x`).
4. Gunakan IP tersebut di HP.

---

## Pengujian Fitur
1. Buka halaman Smart Campus Remote di smartphone.
2. Tekan salah satu tombol:
   - Google Chrome
   - Microsoft Word
   - WhatsApp Desktop
   - Spotify
   - File Explorer
   - Visual Studio Code
3. Pastikan laptop membukakan aplikasi.
4. Status berhasil/gagal akan muncul di bagian **Status Terakhir**.

---

## Catatan Teknis (untuk mahasiswa pemula)
- Endpoint utama:
  - `POST /open_app` untuk membuka aplikasi.
- Server Flask dibuat dengan:
  - `host='0.0.0.0'` supaya dapat diakses dari perangkat lain pada jaringan yang sama.

---

## Troubleshooting (Umum)
### Flask tidak bisa diakses dari HP
- Pastikan HP dan laptop pada **WiFi yang sama**.
- Pastikan laptop firewall mengizinkan akses port `5000`.

### Tombol gagal membuka aplikasi
- Bisa jadi path aplikasi tidak sama dengan yang terdeteksi.
- Solusi paling mudah: install aplikasi standar atau edit path pada `APP_ACTIONS` di `app.py`.

