# moestech-agy-config

Private sync repository untuk **Antigravity Skills** (`~/.gemini/config/skills/`) dan **Profil Suara MoesTech** (`youtube/voice.md`, `instagram/voice.md`) lintas perangkat.

> **Keamanan:** File `mcp_config.json` (berisi API key) sengaja **tidak** ikut disinkronkan (diblokir di `.gitignore`). Gunakan `mcp_config.example.json` sebagai acuan saat setup device baru.

## 1. Pasang di Device Baru

```bash
git clone https://github.com/moesstudio/moestech-agy-config.git
cd moestech-agy-config
./sync.sh pull
./sync.sh install-hook
```

Perintah `./sync.sh install-hook` mendaftarkan hook `SessionStart` di `~/.gemini/config/hooks.json` agar Antigravity otomatis menjalankan `./sync.sh auto --hook` **1x sehari** saat sesi pertama dibuka (sesi berikutnya di hari yang sama langsung skip instan `<10ms`, dan aman jika sedang offline).

## 2. Sinkronisasi Manual

- **Setelah menambah/mengubah skill di Device A:**
  ```bash
  ./sync.sh push "Tambah skill baru"
  ```
- **Untuk mengambil update terbaru secara manual di Device B:**
  ```bash
  ./sync.sh pull
  ```
