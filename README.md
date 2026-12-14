# subGen — Simple Video Subtitle Generator

**subGen** is a small desktop tool that takes any video on your computer, **listens to the speech using OpenAI Whisper**, creates a `.srt` subtitle file, and **burns those subtitles directly into a new `_subtitled.mp4` video** using FFmpeg.

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB.svg?logo=python&logoColor=white)](requirements.txt)
[![Whisper](https://img.shields.io/badge/Speech--to--Text-OpenAI%20Whisper-111827.svg)](utils/transcriber.py)
[![FFmpeg](https://img.shields.io/badge/Video-FFmpeg-007808.svg?logo=ffmpeg&logoColor=white)](utils/embed.py)
[![Status](https://img.shields.io/badge/Status-Initiated%20Prototype-blue.svg)](#what-works-today)

---

## What It Does (In Plain English)

1. Pick a video file from your computer.
2. Choose the spoken language (`en`, `es`, `fr`, `de`, or `zh`).
3. Click **Generate Subtitles** — subGen transcribes the audio into `.srt` subtitles and saves a new copy (`<video>_subtitled.mp4`) with subtitles burned onto the screen.

## What Works Today vs. Still To Do

| Feature | Status | Notes |
|---|---|---|
| Simple desktop file picker & language menu (`PySimpleGUI`) | Implemented | `app.py` |
| Audio transcription to `.srt` via Whisper `base` model | Implemented | `utils/transcriber.py` (fixed `openai-whisper` package name) |
| Subtitle burn-in with FFmpeg (`libx264` video + copied audio) | Implemented | `utils/embed.py` (now escapes Windows `C:\` paths & spaces) |
| Background worker thread (keep window responsive) | Not built yet | UI currently waits while Whisper/FFmpeg run |
| Model size picker, progress bar & `ffmpeg` PATH check | Not built yet | Always uses Whisper `base` model |
| Cleaning up unused `utils/srt.py` stub & tests | Not built yet | Live clip verification pending |

## How to Run It Yourself

1. **Install FFmpeg** on your computer and make sure `ffmpeg` works in your terminal.
2. **Install Python packages:**
   ```bash
   python -m venv venv
   venv\Scripts\Activate.ps1   # or source venv/bin/activate
   pip install -r requirements.txt
   ```
3. **Launch the app:**
   ```bash
   python app.py
   ```
