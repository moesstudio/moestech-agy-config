---
name: voxcpm
description: >-
  Synthesize realistic multilingual speech (30 languages including Indonesian and English),
  design new voices from text descriptions, and clone voices at 48kHz using the local voxcpm CLI
  (OpenBMB/VoxCPM2) on Apple Silicon MPS, CPU, or CUDA. Use when the user asks to generate
  voiceovers, text-to-speech, voice design, voice cloning, or batch audio synthesis with VoxCPM.
---

# VoxCPM (VoxCPM2) Speech Synthesis & Voice Cloning

`voxcpm` drives OpenBMB's tokenizer-free VoxCPM2 model for 30-language speech synthesis,
natural-language voice design, controllable voice cloning, and 48kHz studio-quality WAV output.

## Fast Mode on Apple Silicon: `voxcpm-fast` (Recommended)

On Apple Silicon Macs, PyTorch MPS forces VoxCPM2 up to `float32` (~8–9 GB RAM), which can be
very slow on 16 GB unified memory. **`voxcpm-fast`** wraps `llama.cpp-omni`'s native C++ Metal
engine (`voxcpm2-cli`) with `VoxCPM2-BaseLM-Q8_0.gguf` + `VoxCPM2-Acoustic-F16.gguf` for
dramatically faster 48kHz generation with studio-natural quality.

```bash
# Voice Design (natural-language description, no reference audio)
voxcpm-fast \
  -t "Selamat datang di studio produksi audio generasi terbaru." \
  --control "Male narrator, warm baritone, calm, clear studio voice" \
  -o out.wav \
  --seed 42

# Controllable Voice Cloning (reference audio + optional style control)
voxcpm-fast \
  -t "Ini contoh suara hasil kloning di Apple Silicon." \
  -r path/to/voice.wav \
  --control "Warm, natural pace" \
  -o cloned.wav

# Ultimate Voice Cloning (reference audio + exact transcript; do NOT combine with --control)
voxcpm-fast \
  -t "Lanjutan kalimat yang ingin diucapkan." \
  --prompt-wav path/to/voice.wav \
  --prompt-text "Transkrip persis dari audio referensi." \
  -o ultimate_cloned.wav
```

Use Python `voxcpm` (`design` / `clone` / `batch`) below as fallback when you need batch mode,
LoRA adapters, or word/character timestamps.

## 1. Check the install

```bash
voxcpm-fast --help   # Fast Metal C++ GGUF Q8_0 wrapper
voxcpm --help        # Official Python CLI (fallback / batch / timestamps)
```

If `voxcpm` is missing, ask the user before installing, then install into an isolated Python 3.11
tool environment:

```bash
uv tool install --python 3.11 voxcpm
# Optional word/char timestamps:
# uv tool install --python 3.11 "voxcpm[timestamps]"
```

The first synthesis run downloads `openbmb/VoxCPM2` weights (~4–5 GB) from Hugging Face Hub into
the local cache unless `--model-path` or `--local-files-only` is provided.

## 2. Voice Design (`voxcpm design`)

Create a voice from a text description without reference audio:

```bash
voxcpm design \
  --text "Selamat datang di studio produksi audio generasi terbaru." \
  --control "Male narrator, warm baritone, calm and clear studio tone" \
  --output out.wav \
  --device auto
```

Key flags:
- `--text` / `-t`: Text to synthesize (30 languages supported, no language tag needed).
- `--control`: Natural-language voice style, gender, age, tone, pace, or emotion description.
- `--output`: Output `.wav` file path (48kHz for VoxCPM2).
- `--cfg-value`: Classifier-free guidance scale (`0.1`–`10.0`, recommended `1.0`–`3.0`, default `2.0`).
- `--inference-timesteps`: Diffusion steps (`1`–`100`, recommended `4`–`30`, default `10`).
- `--normalize`: Enable text normalization (numbers, dates, symbols).
- `--seed`: Integer seed for reproducible voice characteristics (available on newer git builds only; not in PyPI `2.0.3`).

**Validation rule**: `voxcpm design` rejects `--prompt-audio`, `--reference-audio`, `--prompt-text`,
and `--prompt-file`. Use `voxcpm clone` whenever cloning a reference clip.

## 3. Voice Cloning (`voxcpm clone`)

### Controllable Voice Cloning (VoxCPM2, no transcript required)

Clones timbre from `--reference-audio` while steering emotion, pace, or style with `--control`:

```bash
voxcpm clone \
  --text "Ini adalah contoh kloning suara dengan intonasi santai." \
  --reference-audio path/to/voice.wav \
  --control "Warm, unhurried, friendly pace" \
  --output cloned.wav \
  --device auto
```

### Ultimate Voice Cloning (continuation with transcript)

Preserves exact vocal rhythm, timbre, and nuance by providing both prompt audio and its transcript:

```bash
voxcpm clone \
  --text "Lanjutan kalimat yang ingin diucapkan." \
  --prompt-audio path/to/voice.wav \
  --prompt-text "Transkrip persis dari audio referensi." \
  --reference-audio path/to/voice.wav \
  --output ultimate_cloned.wav
```

**Important constraints**:
- `--prompt-audio` (`-pa`) requires `--prompt-text` (`-pt`) or `--prompt-file`.
- `--control` **cannot** be combined with `--prompt-text` or `--prompt-file`.
- Add `--denoise` to run speech enhancement on noisy prompt/reference clips (disabled automatically if `--no-denoiser` is passed).

## 4. Batch Processing (`voxcpm batch`)

Synthesize one `.wav` per non-empty line from a text file (`output_001.wav`, `output_002.wav`, ...):

```bash
voxcpm batch \
  --input lines.txt \
  --output-dir ./outs \
  --control "Clear female presenter, neutral pace" \
  --device auto
```

Also supports `--reference-audio` or `--prompt-audio` + `--prompt-text`/`--prompt-file` across all lines.

## 5. Apple Silicon (MPS) & 16 GB RAM Guidance

- `--device` accepts `auto`, `cpu`, `mps`, `cuda`, or `cuda:N` (`auto` picks MPS on Apple Silicon when available).
- On 16 GB unified memory Macs:
  - Pass `--no-denoiser` when reference audio is already clean (or in `design` mode) to avoid loading the extra ZipEnhancer denoiser model into memory.
  - Pass `--no-optimize` if `torch.compile` or model optimization triggers errors or excessive compile latency on MPS.
- Lower `--inference-timesteps` (e.g. `6`–`10`) for faster previews, or increase (`15`–`25`) for higher fidelity.

## 6. Model Selection & Offline Cache

- `--hf-model-id`: Defaults to `openbmb/VoxCPM2`. Alternatives include `openbmb/VoxCPM1.5` and `openbmb/VoxCPM-0.5B` (note: `--reference-audio` requires VoxCPM2).
- `--model-path`: Load weights from a local directory instead of Hugging Face Hub.
- `--cache-dir`: Override Hugging Face cache directory.
- `--local-files-only`: Fail fast if weights are not already cached locally (no network calls).

## Boundaries

- Only clone a person's voice with their explicit consent, and respect applicable laws and platform terms.
- Do not fabricate audio duration or quality metrics without running `voxcpm` and inspecting the generated `.wav`.
