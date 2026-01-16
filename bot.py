import os
import logging
import asyncio
from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, CommandHandler, MessageHandler, filters
import yt_dlp
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

TOKEN = os.getenv("TELEGRAM_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await context.bot.send_message(
        chat_id=update.effective_chat.id,
        text="Hello! I can download videos from YouTube, Facebook, and more. Just send me a link!"
    )

async def download_video(update: Update, context: ContextTypes.DEFAULT_TYPE):
    url = update.message.text
    status_msg = await context.bot.send_message(
        chat_id=update.effective_chat.id,
        text=f"Processing URL: {url}...\nPlease wait, downloading..."
    )

    try:
        # Create downloads directory if it doesn't exist
        if not os.path.exists('downloads'):
            os.makedirs('downloads')

        ydl_opts = {
            'outtmpl': 'downloads/%(title)s.%(ext)s',
            'format': 'best[ext=mp4]/best',  # Prefer MP4
            'noplaylist': True,
        }

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            file_path = ydl.prepare_filename(info)
            title = info.get('title', 'Video')

        # Check file size (Telegram limits bots to 50MB for sending files)
        file_size_mb = os.path.getsize(file_path) / (1024 * 1024)
        
        if file_size_mb > 49:
             await context.bot.send_message(
                chat_id=update.effective_chat.id,
                text=f"Sorry, the video is too large ({file_size_mb:.2f} MB). Telegram bots are limited to 50MB uploads."
            )
             # Clean up
             if os.path.exists(file_path):
                os.remove(file_path)
             return

        await context.bot.send_message(
            chat_id=update.effective_chat.id,
            text="Download complete! Uploading to Telegram..."
        )

        await context.bot.send_video(
            chat_id=update.effective_chat.id,
            video=open(file_path, 'rb'),
            caption=title,
            supports_streaming=True
        )

        # Cleanup
        if os.path.exists(file_path):
            os.remove(file_path)

        await context.bot.delete_message(chat_id=update.effective_chat.id, message_id=status_msg.message_id)


    except Exception as e:
        logging.error(f"Error downloading video: {e}")
        await context.bot.send_message(
            chat_id=update.effective_chat.id,
            text=f"An error occurred: {str(e)}"
        )

if __name__ == '__main__':
    if not TOKEN:
        print("Error: TELEGRAM_TOKEN not found. Please set it in a .env file or environment variables.")
        exit(1)
    
    application = ApplicationBuilder().token(TOKEN).build()
    
    start_handler = CommandHandler('start', start)
    # Filter for text that looks like a URL could be improved, but 'TEXT' captures everything for now
    video_handler = MessageHandler(filters.TEXT & (~filters.COMMAND), download_video)
    
    application.add_handler(start_handler)
    application.add_handler(video_handler)
    
    print("Bot is running...")
    application.run_polling()
