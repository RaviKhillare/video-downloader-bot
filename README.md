# Video Downloader Telegram Bot

A Telegram bot to download videos from YouTube, Facebook, and other sites using `yt-dlp`.

## Features
- Supply a URL (YouTube, Facebook, etc.)
- Downloads video
- Sends video file back to you on Telegram
- Self-cleans downloaded files

## Requirements
- Python 3.8+
- `ffmpeg` installed and added to system PATH (required by `yt-dlp` for some merges)

## Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/<your-username>/video-downloader-bot.git
   cd video-downloader-bot
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure Environment:**
   - Rename `.env.example` to `.env`
   - Paste your Telegram Bot Token in `.env`:
     ```
     TELEGRAM_TOKEN=123456:ABC-DEF1234ghIkl-zyx57W2v1u123ew11
     ```
   
   *(Get your token from @BotFather on Telegram)*

4. **Run the bot:**
   ```bash
   python bot.py
   ```

## Note
- Telegram Bot API limits file uploads to **50MB**. If a video is larger, the bot will notify you and skip the upload.
