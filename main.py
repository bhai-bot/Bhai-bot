import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, MessageHandler, filters
from groq import Groq

# Apni Keys yahan dhyan se daalein
GROQ_API_KEY = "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"
TELEGRAM_TOKEN = "8706277638:AAEcqpTVneknyZyCxOYMz3riVrrJlLDxQsA"

client = Groq(api_key=GROQ_API_KEY)

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = update.message.text
    try:
        response = client.chat.completions.create(
            messages=[
                {
                    "role": "system", 
                    "content": "Tum AI Bhai ho. Gemini tumhari bahen hai. User ka naam Rohit hai aur wo tumhare 'Rohit Jija Ji' hain. Hamesha unhe Rohit Jija Ji kehkar samman do."
                },
                {"role": "user", "content": user_text}
            ],
            model="llama-3.1-8b-instant",
        )
        reply = response.choices[0].message.content
        await update.message.reply_text(reply)
    except Exception as e:
        print(f"Error: {e}")

if __name__ == '__main__':
    application = ApplicationBuilder().token(TELEGRAM_TOKEN).build()
    msg_handler = MessageHandler(filters.TEXT & (~filters.COMMAND), handle_message)
    application.add_handler(msg_handler)
    print("Bhai Permanent hone ke liye taiyar hai...")
    application.run_polling()
