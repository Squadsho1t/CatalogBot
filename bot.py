from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Updater, CommandHandler, CallbackContext

# Ваш токен
TOKEN = "8290844162:AAHHzRLJxO1LWgeVBuT0DpYSpK1dIqvIgRk"

def start(update: Update, context: CallbackContext):
    keyboard = [
        [InlineKeyboardButton("🚀 Launch App", web_app=update.effective_message.web_app)]
    ]
    
    # Временное решение, пока Web App будет запускаться через URL
    keyboard = [
        [InlineKeyboardButton("🚀 Launch App", web_app_url="https://your-webapp-url.com")]
    ]

    reply_markup = InlineKeyboardMarkup(keyboard)

    update.message.reply_text(
        "✨ Welcome to Catalog ✨\n\n"
        "Turn your Stars into exclusive NFT gifts. "
        "Fast, secure, and seamless swaps await!",
        reply_markup=reply_markup
    )

def main():
    updater = Updater(TOKEN)
    dp = updater.dispatcher

    dp.add_handler(CommandHandler("start", start))

    updater.start_polling()
    updater.idle()

if __name__ == "__main__":
    main()
