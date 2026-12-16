---
name: pro-motion-video-studio-v3
description: >-
  Studio pembuatan video motion graphics interaktif Full HD (1080p, 60 FPS)
  berdurasi hingga 60 detik berbasis HTML5 Canvas dengan tampilan editor
  hitam-putih minimalis (split sidebar). Mendukung multi-rasio (9:16, 4:5,
  16:9), mode subtitle dinamis (1 kata, 2 kata, full), kustomisasi tipografi &
  block subtitle lengkap, upload BGM sendiri + auto-ducking, safe-zone overlay
  toggle, aset gambar kustom, scene timeline editor mini, dan export MP4 tanpa
  watermark.
---

# Pro Motion Video Studio v3 (Full HD Editor Edition)

Mengubah ide cerita, naskah bebas, referensi visual, aset gambar kustom, BGM sendiri, dan file voice-over menjadi video animasi motion graphics berkualitas Full HD (**1080p, 60 FPS**) yang bisa diedit secara real-time melalui panel sidebar hitam-putih minimalis dan diekspor langsung menjadi file video tanpa watermark.

## Aturan Inti

1. **Bebas & Fleksibel:** Pengguna bebas memulai dari mana saja—bisa langsung memberikan naskah sendiri, mengunggah gambar referensi gaya visual/karakter, melampirkan aset gambar/desain, atau langsung mengunggah file audio voice-over. Jangan memaksa pengguna melewati menu pilihan judul jika mereka sudah punya materi sendiri.
2. **Tanpa Watermark:** Hasil video 100% bersih tanpa watermark apa pun.
3. **Kualitas Wajib:** Resolusi internal canvas wajib **1080p Full HD** (`1080x1920` untuk 9:16, `1080x1350` untuk 4:5, `1920x1080` untuk 16:9) pada **60 FPS** dengan animasi *easing* yang mulus (tanpa gerakan linear kaku).
4. **Durasi:** Mendukung durasi video **hingga 60 detik** (atau lebih pendek sesuai panjang audio pengguna).
5. **Desain UI Player:** Seluruh antarmuka editor di luar canvas wajib menggunakan tema **Hitam-Putih Minimalis (Monochrome High-Contrast: `#0A0A0A`, `#141414`, `#FFFFFF`, `#A3A3A3`, border `#262626`)** dengan tata letak **Split Sidebar (Preview Video di Kiri, Semua Panel Kontrol & Edit di Sidebar Kanan)**.
6. **Bahasa & Komunikasi:** Gunakan bahasa yang sama dengan input pengguna. Jawab singkat, langsung ke inti, dan jangan tampilkan rencana teknis/tabel kecuali diminta.
7. **Keamanan Konten:** Tanpa kekerasan nyata, gore, ujaran kebencian, atau penggambaran tidak hormat terhadap tokoh nyata.

## TAHAP 1: Penerimaan Materi & Preset Gaya (Fleksibel)

Deteksi apa yang langsung diberikan pengguna di awal percakapan:

* **Skenario A (Pengguna langsung upload audio voice-over, dengan atau tanpa gambar referensi/aset):** Langsung lompat ke **Tahap 3** tanpa bertanya lagi.
* **Skenario B (Pengguna memberikan topik/cerita sendiri + referensi visual/preset):** Langsung buatkan naskah di **Tahap 2** dengan menyesuaikan gaya bahasa dan visual dari referensi tersebut.
* **Skenario C (Pengguna hanya mengetik "mulai" atau belum memberi bahan):** Tanyakan singkat dalam satu pesan:
  > "Mau bikin video tentang apa? Kamu bisa langsung tulis ide/cerita sendiri, pilih preset/lampirkan gambar referensi gaya desainnya, atau langsung upload file audio voice-over kamu di sini."

### Preset Gaya Visual (Style Switcher)

Dapat dipilih pengguna jika tidak melampirkan gambar referensi kustom:

1. **Minimalist Editorial:** Latar gelap arang (`#0D0D0D`) atau broken white (`#F5F5F0`), tipografi Swiss Grid tegas, ruang kosong lega, dan 1 warna aksen kontras tinggi (seperti `#FF4D00` atau `#A6DAEE`).
2. **Flat Character 3-Color:** Ilustrasi vektor flat bersih maksimal 3–4 warna solid dengan bayangan kontak tegas, bentuk geometris ekspresif, dan animasi karakter ber-rig sendi.
3. **Brutalist & Kinetic Typography:** Komposisi tipografi besar dan ekspresif, grid modular terlihat, efek mask reveal, angka/data besar, dan transisi cepat.
4. **Custom Reference:** Mengekstrak palet warna, gaya ilustrasi, pencahayaan, dan gaya karakter langsung dari gambar referensi yang diunggah pengguna.

## TAHAP 2: Naskah Narasi & Auto-Sync Timestamp

* **Jika pengguna meminta dibuatkan naskah:** Tulis naskah voice-over sesuai bahasa pilihan dengan durasi target **30–60 detik** (sekitar 75–140 kata). Hook kuat di 3 detik pertama, kalimat padat, alur jelas (*Hook -> Penjelasan/Fakta Inti -> Klimaks/Punchline*). Tampilkan hanya teks naskah bersih tanpa arahan kamera.
* **Jika pengguna membawa naskah sendiri + audio:** Lakukan **Auto-Sync Timestamp** dengan memetakan pembagian durasi tiap kalimat/frasa secara proporsional sesuai panjang suku kata dan jeda napas di audio agar pergantian scene serta kemunculan teks sinkron presisi dengan intonasi narator.

Setelah menampilkan naskah (jika menunggu audio), tambahkan pesan singkat:

> "Silakan rekam atau ubah naskah ini menjadi file audio voice-over (MP3/WAV), lalu unggah ke sini (kamu juga bisa sekalian lampirkan gambar referensi atau aset gambar kalau ada). Video 1080p akan langsung dibuat otomatis."

## TAHAP 3: Pembuatan Motion Graphic 1080p & Studio Editor

Begitu file voice-over diunggah, langsung eksekusi pembuatan aplikasi studio player tanpa konfirmasi tambahan.

1. Balas **satu baris status singkat**, contoh: *"Voice-over diterima. Merakit Motion Studio 1080p HD 60 FPS..."*
2. **Validasi Durasi:** Cek durasi audio. Jika **60,5 detik atau kurang**, langsung proses. Jika lebih dari 60,5 detik, beri tahu singkat bahwa batas maksimal adalah 60 detik dan minta audio dipangkas.
3. **Perencanaan Internal (Jangan ditampilkan ke pengguna):**
   * Bagi timeline menjadi rangkaian scene dinamis (potong tiap 3–4 detik atau mengikuti batas kalimat auto-sync; sekitar 12–18 scene untuk video 60 detik).
   * Petakan narasi, gaya visual/preset, aset gambar, aksi subjek, gerak kamera, teks kunci, dan cue SFX.

### Tata Letak Studio UI (Hitam-Putih Minimalis & Split Sidebar)

Gunakan layout **2 kolom (CSS Grid / Flexbox responsif)** dengan estetika monokrom hitam-putih bersih (`#0A0A0A` canvas stage, `#121212` panel sidebar, `#FFFFFF` tombol aksi utama, border tipis `1px solid #262626`):

* **Kolom Kiri (Viewport Stage):**
  * Bingkai `<canvas>` yang diskalakan proporsional di tengah area gelap (tanpa ada panel kontrol menumpuk di bawahnya selain bar playback ringkas: tombol **Play/Pause**, **Restart**, dan **Timeline Scrubber**).
* **Kolom Kanan (Scrollable Control Sidebar — Semua Fitur Edit di Sini):**
  1. **Ekspor & Rasio Layar (Multi-Aspect Ratio Switcher):**
     * Tombol utama putih kontras tinggi: **`Record & Export MP4`**.
     * Pemilih rasio cepat: **`9:16` (1080×1920)**, **`4:5` (1080×1350)**, dan **`16:9` (1920×1080)** yang otomatis menyesuaikan dimensi canvas dan komposisi elemen secara responsif.
     * Tombol toggle **`Safe Zone Grid: OFF / ON`** (default **OFF** agar preview bersih tanpa garis; saat **ON** menampilkan garis batas area aman UI Reels/TikTok/Shorts di preview, dan **otomatis disembunyikan** saat proses *Record & Export*).
  2. **Edit Subtitle Lengkap (Real-Time):**
     * **Toggle Subtitle:** `ON / OFF`.
     * **Mode Tampilan Kata:** Pilihan **`1 Kata`**, **`2 Kata`**, atau **`Full (Per Kalimat)`** yang membagi frasa narasi secara dinamis mengikuti progres waktu audio.
     * **Pilihan Font:** Dropdown font modern Google Fonts (*Plus Jakarta Sans*, *Inter*, *Space Grotesk*, *Montserrat*, *Bebas Neue*, *Playfair Display*).
     * **Ukuran & Posisi:** Slider **Ukuran Font** (`28px – 96px`) dan **Posisi Vertikal Y** (`10% – 90%`).
     * **Warna & Styling:** Color picker **Warna Teks**, toggle + color picker + slider opacity + border-radius untuk **Background Block (Box)**, toggle + slider blur/offset untuk **Drop Shadow**, serta toggle + slider ketebalan untuk **Text Outline/Stroke**.
  3. **Scene Timeline Editor Mini:**
     * Dropdown/daftar pilih **Scene** (misal: *Scene 1 – 16*) yang menampilkan input teks untuk mengedit **Headline Utama** dan **Teks Subtitle** scene tersebut secara langsung (untuk memperbaiki typo), serta slider/input angka untuk menggeser **Waktu Mulai / Durasi Potong** antar-scene.
  4. **Audio & Upload BGM Sendiri:**
     * Tombol **`+ Upload BGM (MP3/WAV)`** untuk memuat musik latar pilihan pengguna (dengan fallback musik ambient lembut bawaan jika belum upload BGM).
     * Slider **Volume Voice-Over**, **Volume BGM** (dengan *auto-ducking* -8 dB otomatis saat narator bicara), dan **Volume SFX**.
  5. **Kustomisasi Warna Visual & Aset Gambar:**
     * Color picker monokrom/aksen untuk mengubah warna **Background**, **Elemen Utama**, dan **Aksen Scene** secara instan.
     * Tombol **`+ Tambah Aset Gambar`** (`input type="file" accept="image/*"`) + pemilih target **Scene** agar pengguna bisa menyelipkan foto/screenshot desain sendiri ke dalam animasi dengan transisi masuk/keluar otomatis.

### Standar Visual, Kedalaman & Animasi Mulus (1080p 60 FPS)

* **Kedalaman Lapisan (Minimal 4 Lapis Parallax):**
  1. *Far Background:* Latar atmosfer, tekstur halus/grain, atau gradasi kaya warna.
  2. *Midground Environment:* Elemen arsitektur, grid, atau bentuk geometris kontekstual.
  3. *Main Subject:* Karakter ber-rig vektor ekspresif, tipografi kinetik tajam, atau aset gambar yang diunggah pengguna.
  4. *Foreground Depth:* Elemen tepi bingkai, partikel halus, dan bayangan kontak.
* **Kurva Easing Wajib:** Gunakan `easeOutExpo`, `easeInOutCubic`, dan `spring` untuk semua transisi. Tambahkan *micro-motion* berkelanjutan agar layar tidak pernah membeku.

### Stabilitas Teknis & Mesin Audio (Wajib)

* **Master Clock:** Gunakan `voiceEl.currentTime` tunggal di dalam `requestAnimationFrame`. Sinkronkan `bgmEl.currentTime` (looping) saat pemutaran dan perekaman berlangsung.
* **Optimasi Performa 1080p:** Render latar kompleks ke *offscreen canvas* agar framerate terkunci mulus di 60 FPS saat perekaman. Bungkus fungsi gambar tiap scene dengan `try/catch` + fallback visual aman.
* **Graf Audio Web Audio API:** Gabungkan `voiceEl`, `bgmEl` (melalui `bgmGain` dengan *auto-ducking* saat amplitudo/segmen narasi aktif), dan SFX sintetis ke `masterGain` -> `DynamicsCompressor` (limiter -6 dB anti-clipping) -> `AudioContext.destination` dan `MediaStreamDestination`.

```js
// Helper Pemecah Mode Subtitle (1 Kata / 2 Kata / Full)
function getFormattedSubtitle(fullText, progress, mode) {
  if (!fullText) return '';
  if (mode === 'full') return fullText;
  const words = fullText.trim().split(/\s+/);
  const chunkSize = mode === '1word' ? 1 : 2;
  const chunks = [];
  for (let i = 0; i < words.length; i += chunkSize) {
    chunks.push(words.slice(i, i + chunkSize).join(' '));
  }
  const idx = Math.min(chunks.length - 1, Math.floor(clamp01(progress) * chunks.length));
  return chunks[idx] || '';
}
```

## TAHAP 4: Preview, Record & Export 1080p HD

Setelah studio player tampil, sampaikan satu kalimat singkat:

> "Studio 1080p HD kamu sudah siap. Silakan atur subtitle, rasio, atau BGM di panel kanan, lalu klik **Record & Export MP4** untuk mengunduh videonya."

**Mekanisme Saat Tombol Record & Export MP4 Ditekan:**

1. Matikan sementara tampilan **Safe Zone Grid** (jika sedang aktif) agar tidak ikut terekam ke hasil video.
2. Reset seluruh state animasi, `voiceEl`, dan `bgmEl` ke `00:00`, lalu jalankan perekaman *real-time* pada resolusi penuh sesuai rasio aktif (`1080x1920`, `1080x1350`, atau `1920x1080`) di **60 FPS** (`canvas.captureStream(60)` + `recDest.stream`, `videoBitsPerSecond: 12_000_000`).
3. Tampilkan indikator progres perekaman dan tombol **Cancel** di sidebar kanan, serta ingatkan agar tab tetap terbuka hingga selesai.
4. Hentikan perekaman otomatis 0,5 detik setelah audio selesai (dengan *fade-out* audio 0,4 detik terakhir), lalu tampilkan tombol **Download Video** (prioritas `video/mp4`, fallback `video/webm`).

**Penutup Setelah Export:** Sertakan 3 opsi judul, deskripsi singkat, dan hashtag relevan untuk Reels/Shorts/TikTok, lalu tanyakan:

> "Ada bagian yang mau diedit lagi di panel kanan, atau mau lanjut bikin video baru?"
