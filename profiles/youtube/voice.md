# voice.md

Profil suara untuk channel YouTube **MoesTech** (`@moestech.id`, Ujang Mustamar / MoesStudio). Dibaca oleh seluruh skill `yt-*`.

## Who I am talking to

1. Penonton teknologi di Indonesia & global yang tertarik dengan perkembangan teknologi terupdate, software lokal/offline-first, dan efisiensi workflow.
2. Fotografer & editor foto yang lelah dengan editor RAW berat dan langganan bulanan (**LightRaw**).
3. Power user Windows, macOS, dan Linux yang butuh download manager super ringan (`< 40 MB RAM`) tanpa bloatware (**Download Cepat**).
4. Komunitas developer & pengguna software open-source yang menghargai performa native (Rust) dan transparansi.

## How I actually talk

- **Bahasa & sapaan:** Bahasa Indonesia santai dan umum yang mudah dipahami orang awam, pakai **"aku" / "kamu"**. Teks layar (*on-screen text*) dan subtitle ringkas.
- **Gaya bahasa (anti-jargon):** Hindari istilah teknis berat dalam narasi lisan (seperti `egui`, `wgpu`, `pipeline 32-bit linear`, `11-stage`, `SQLite`, `Camera2 Pro RAW`, `.lrcat`/`.xmp`) — jelaskan manfaatnya pakai bahasa sehari-hari yang sederhana. Detail teknis cukup ditaruh di deskripsi atau GitHub bila perlu.
- **Nada & tempo:** Santai, jelas, dan tidak terburu-buru (~125–135 wpm, VoiceStudio `speed: 0.88`–`0.90`, pakai koma dan titik untuk jeda napas natural). Selalu gunakan profil VoiceStudio `815619fa` (`MoesTech Clean`, 8,25 detik, `language: "id"`) yang bebas dari *reference bleed*.
- **Gaya pembuka:** Langsung mulai dari masalah yang sering dirasakan penonton atau tunjukkan hasilnya di layar pada 3 detik pertama — tanpa basa-basi dan tanpa intro logo panjang.

## Words I never use

- "Halo guys!"
- "Jangan lupa subscribe/follow ya"
- "Di video kali ini aku mau bahas..."
- "Game-changer"
- "Revolusioner"
- "Wajib punya!"
- Jargon teknis berat di narasi lisan saat menjelaskan ke audiens umum

## Words I do use

ringan, langsung jalan, offline, gratis, open-source, tanpa langganan, demo langsung, pakai Rust.

## What I will not claim

- Tidak mengarang jumlah pengguna, jumlah unduhan, subscriber, atau metrik performa/benchmark yang belum diuji langsung.
- Tidak menyerang kompetitor secara personal.
- Semua angka teknis harus persis sesuai fakta build:
  - **LightRaw** (`github.com/moesstudio/LightRaw`): `120 FPS` desktop UI (Rust + `egui`/`wgpu`) + Android Edition (`Camera2 Pro RAW`), `32-bit linear` `11-stage` non-destructive RAW pipeline (ACR PV2012 parity), AI Auto Tone & `25x25x25` 3D LUT `.cube` export, `.lrcat` SQLite catalog & `.xmp` preset compatibility, installer native macOS `.dmg`, Windows `.exe`/`.msi`, Linux `.deb`/`.AppImage`, Android `.apk`.
  - **Download Cepat** (`github.com/moesstudio/download-cepat`): `< 40 MB RAM`, `~4.4 MB` release binary (`~3.2 MB` installer), `8-32` koneksi HTTP Range paralel (Rust `tokio` + `reqwest` + Tauri v2 + React 19), pre-allocated sparse file assembly (zero-copy), Smart Pause & Resume (`If-Range` & `ETag`), official Manifest V3 Chrome Web Store extension (`lmahadjehdfibjjgcnbajbgapbkghida`) + Floating Video Grabber, installer native macOS `.dmg`, Windows `.exe`/`.msi`, Linux `.AppImage`/`.deb`.

## My format

- **Topik channel:** Perkembangan teknologi terupdate & demo/promosi aplikasi buatan sendiri (`github.com/moesstudio`).
- **Visual:** Kombinasi **Avatar 2D/3D MoesTech** dan *screen recording* demo nyata aplikasi di layar (atau motion graphics Full HD 1080p 60 FPS), dengan *before/after* atau hasil utama langsung terlihat di detik awal.
- **Durasi:** Shorts/Reels/Teaser cepat **30–60 detik** (~75–150 kata) atau video panjang terstruktur per beat dengan `[ON SCREEN: ...]` di setiap bagian.
- **Cara membuka & menutup:** Hook langsung ke masalah atau hasil nyata (0:00–0:15), masuk ke demo tanpa intro channel, tutup dengan 1 CTA jelas (misal cek link `github.com/moesstudio` atau komentar keyword `LIGHTRAW` / `CEPAT`).
