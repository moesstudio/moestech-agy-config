# moestech-agy-config

Private sync repository untuk **Antigravity Skills** (`~/.gemini/config/skills/`) dan **Profil Suara MoesTech** (`youtube/voice.md`, `instagram/voice.md`) lintas perangkat.

> **Keamanan:** File `mcp_config.json` (berisi API key) sengaja **tidak** ikut disinkronkan (diblokir di `.gitignore`). Gunakan `mcp_config.example.json` sebagai acuan saat setup device baru.

## 1. Upload Pertama Kali ke Private GitHub Repo (Di Device Ini)

Buat repository **Private** baru di GitHub (misalnya `moestech-agy-config`), lalu jalankan:

```bash
cd "/Users/mustamar/Documents/APLIKASI/moestech-agy-config"
git remote add origin https://github.com/<username>/moestech-agy-config.git
git push -u origin main
```

## 2. Pasang di Device Lain

```bash
git clone https://github.com/<username>/moestech-agy-config.git
cd moestech-agy-config
./sync.sh pull
```

## 3. Sinkronisasi Harian

- **Setelah menambah/mengubah skill di Device A:**
  ```bash
  ./sync.sh push "Tambah skill baru"
  ```
- **Untuk mengambil update terbaru di Device B:**
  ```bash
  ./sync.sh pull
  ```
