import os
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
import db

BOT_TOKEN = os.getenv("BOT_TOKEN")
VIP_BOT_ID = int(os.getenv("VIP_BOT_ID", "0"))
ADMIN_ID = int(os.getenv("ADMIN_ID", "0"))

db.init()

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    db.add_user(update.effective_user.id)
    await update.message.reply_text("Bot started. Send session file.")

async def handle_doc(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    doc = update.message.document

    bal = db.get_balance(user.id)

    if bal < 0.5:
        await update.message.reply_text("❌ Need minimum $0.5 balance")
        return

    # deduct
    db.add_balance(user.id, -0.5)

    # send to VIP bot
    sent = await context.bot.send_document(
        chat_id=VIP_BOT_ID,
        document=doc.file_id,
        caption=f"User {user.id}"
    )

    await update.message.reply_text("✅ Sent to processing system")

    # notify admin
    await context.bot.send_message(
        ADMIN_ID,
        f"New session from {user.id}\nMessage ID: {sent.message_id}"
    )

def main():
    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.Document.ALL, handle_doc))

    app.run_polling()

if __name__ == "__main__":
    main()