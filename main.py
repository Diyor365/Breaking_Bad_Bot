from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart, Text
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton
import asyncio
import requests

API_TOKEN = "8345890020:AAEEeddwat7zNB8yEWIJuh9tNzfbXPYoXZ8"

# Bot va dispatcher obyektlari
bot = Bot(token=API_TOKEN)
dp = Dispatcher()

# Oddiy tugma yaratish
button = KeyboardButton(text="💀Say my name")
keyboard = ReplyKeyboardMarkup(resize_keyboard=True, keyboard=[[button]])

# /start komandasi uchun handler
@dp.message(CommandStart())
async def start_handler(message: Message):
    await message.answer("😎Hello my friends, I promise you that together, we will prosper.", reply_markup=keyboard)

# Tugma bosilganda ishlaydigan handler
@dp.message(Text(equals="💀Say my name"))
async def send_text(message: Message):
    url = 'https://api.breakingbadquotes.xyz/v1/quotes'
    r = requests.get(url)
    if r.status_code == 200:
        ibora = r.json()[0]['quote']
        muallif = r.json()[0]['author']
        await message.answer(f"🔊{ibora} \n\n🎞️{muallif}")
    else:
        await message.answer("🤬 Stop acting like such a baby. ERROR 404. Not found.")

# Asosiy ishga tushirish funksiyasi
async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())