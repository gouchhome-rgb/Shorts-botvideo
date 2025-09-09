import os
import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes
from process import process_video

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

BOT_TOKEN = os.getenv("BOT_TOKEN")

async def handle_video(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.video:
        file = await update.message.video.get_file()
        input_path = f"temp/{file.file_id}.mp4"
        output_path = f"output/{file.file_id}_processed.mp4"
        await file.download_to_drive(input_path)

        await update.message.reply_text("⏳ Обрабатываю видео...")
        process_video(input_path, output_path)
        await update.message.reply_video(video=open(output_path, "rb"))

if __name__ == "__main__":
    if not BOT_TOKEN:
        raise ValueError("❌ Не найден BOT_TOKEN. Добавь его в переменные окружения Railway.")
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(MessageHandler(filters.VIDEO, handle_video))
    app.run_polling()
