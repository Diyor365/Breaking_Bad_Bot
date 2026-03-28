# import wikipedia
# from telegram import Update
# from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes

# # Wikipedia tilini sozlash (uzbek yoki english)
# wikipedia.set_lang("uz")  # agar xohlasang "en" qilsa ham bo'ladi

# async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
#     user_text = update.message.text

#     try:
#         # maqola qidirish
#         result = wikipedia.summary(user_text, sentences=2)
#         await update.message.reply_text(result)

#     except wikipedia.exceptions.DisambiguationError:
#         await update.message.reply_text("Aniqroq yozing, bu so‘z bir nechta ma'noga ega.")

#     except wikipedia.exceptions.PageError:
#         await update.message.reply_text("Bunday maqola mavjud emas ❌")

# async def main():
#     app = ApplicationBuilder().token("8345890020:AAEEeddwat7zNB8yEWIJuh9tNzfbXPYoXZ8").build()

#     app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

#     print("Bot ishga tushdi...")
#     await app.run_polling()

# import asyncio
# asyncio.run(main())
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes
import wikipedia

# Wikipedia tilini o'rnatish
wikipedia.set_lang("uz")

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = update.message.text
    try:
        page = wikipedia.page(user_text)  # maqolani olish
        content = page.content

        # Juda katta bo'lmasligi uchun bo‘lak-bo‘lak yuborish
        chunk_size = 4000  # Telegramda xabar hajmi cheklangan (~4096)
        for i in range(0, len(content), chunk_size):
            await update.message.reply_text(content[i:i+chunk_size])

    except wikipedia.exceptions.DisambiguationError:
        await update.message.reply_text("Aniqroq yozing, bu so‘z bir nechta ma'noga ega.")

    except wikipedia.exceptions.PageError:
        await update.message.reply_text("Bunday maqola mavjud emas ❌")



    # try:
    #     result = wikipedia.(user_text)
    #     await update.message.reply_text(result)

    # except wikipedia.exceptions.DisambiguationError:
    #     await update.message.reply_text("Aniqroq yozing, bu so‘z bir nechta ma'noga ega.")

    # except wikipedia.exceptions.PageError:
    #     await update.message.reply_text("Bunday maqola mavjud emas ❌")
    
# Botni yaratish
app = ApplicationBuilder().token("8345890020:AAEEeddwat7zNB8yEWIJuh9tNzfbXPYoXZ8").build()

# Xabarlar uchun handler qo'shish
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

print("Bot ishga tushdi...")

# Botni ishga tushurish
app.run_polling()