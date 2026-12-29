import logging
import os

from dotenv import load_dotenv
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, ContextTypes, filters

load_dotenv()
TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
DELETE_ORIGINAL = os.getenv("DELETE_ORIGINAL", "false").lower() == "true"

logging.basicConfig(
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    level=os.getenv("LOG_LEVEL", "INFO"),
)
log = logging.getLogger("censorme")


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.effective_message.reply_text(
        "👋 Hai, aku CensorMe!\n\n"
        "Kirim foto, GIF, atau video ke chat ini. Aku akan mengirim ulang "
        "medianya menggunakan fitur native Telegram Spoiler, jadi media "
        "tertutup sampai penerima mengetuknya.\n\n"
        "Catatan: bot mengirim salinan media sebagai pesan baru. "
        "Bot tidak mengubah pesan asli yang dikirim pengguna."
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.effective_message.reply_text(
        "Cara pakai: kirim foto, GIF, atau video.\n"
        "CensorMe akan mengirim ulang media dengan spoiler native Telegram."
    )


async def handle_media(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = update.effective_message
    if not msg:
        return

    try:
        if msg.photo:
            # Telegram native spoiler for photos.
            photo = msg.photo[-1]
            await context.bot.send_photo(
                chat_id=msg.chat_id,
                photo=photo.file_id,
                caption=msg.caption,
                caption_entities=msg.caption_entities,
                has_spoiler=True,
                reply_to_message_id=msg.message_id,
                allow_sending_without_reply=True,
            )
        elif msg.animation:
            # Telegram Bot API supports has_spoiler for animations.
            animation = msg.animation
            await context.bot.send_animation(
                chat_id=msg.chat_id,
                animation=animation.file_id,
                caption=msg.caption,
                caption_entities=msg.caption_entities,
                has_spoiler=True,
                reply_to_message_id=msg.message_id,
                allow_sending_without_reply=True,
            )
        elif msg.video:
            video = msg.video
            await context.bot.send_video(
                chat_id=msg.chat_id,
                video=video.file_id,
                caption=msg.caption,
                caption_entities=msg.caption_entities,
                has_spoiler=True,
                reply_to_message_id=msg.message_id,
                allow_sending_without_reply=True,
            )
        elif msg.document:
            # Documents do not have Telegram's native media spoiler flag.
            # GIFs sent as documents are re-sent as animations when possible.
            doc = msg.document
            mime = (doc.mime_type or "").lower()
            name = (doc.file_name or "").lower()
            if mime == "video/mp4" or name.endswith(".mp4"):
                await context.bot.send_video(
                    chat_id=msg.chat_id,
                    video=doc.file_id,
                    caption=msg.caption,
                    caption_entities=msg.caption_entities,
                    has_spoiler=True,
                    reply_to_message_id=msg.message_id,
                    allow_sending_without_reply=True,
                )
            elif mime == "image/gif" or name.endswith(".gif"):
                await context.bot.send_animation(
                    chat_id=msg.chat_id,
                    animation=doc.file_id,
                    caption=msg.caption,
                    caption_entities=msg.caption_entities,
                    has_spoiler=True,
                    reply_to_message_id=msg.message_id,
                    allow_sending_without_reply=True,
                )
            else:
                await msg.reply_text(
                    "Format dokumen ini tidak mendukung native Telegram Spoiler. "
                    "Kirim sebagai foto, GIF/animation, atau video biasa."
                )
        else:
            return

        if DELETE_ORIGINAL:
            try:
                await msg.delete()
            except Exception:
                log.warning("Could not delete original message; check bot permissions.")

    except Exception:
        log.exception("Failed to resend media with spoiler")
        await msg.reply_text(
            "⚠️ Gagal mengirim ulang media sebagai spoiler. "
            "Pastikan bot punya izin mengirim media di chat/grup ini."
        )


def main():
    if not TOKEN:
        raise RuntimeError("TELEGRAM_BOT_TOKEN belum diatur. Salin .env.example menjadi .env.")
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    media_filter = filters.PHOTO | filters.ANIMATION | filters.VIDEO | filters.Document.ALL
    app.add_handler(MessageHandler(media_filter, handle_media))
    log.info("CensorMe is running")
    app.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
