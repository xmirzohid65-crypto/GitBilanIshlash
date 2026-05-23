import aiohttp

from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message
from deep_translator import GoogleTranslator

API_KEY = 'ad44fee456d6a1d090bd4842'
router = Router()


@router.message(Command("help"))
async def bot_help(message: Message):
    text = (
        "Buyruqlar:",
        "/start - Botni ishga tushirish",
        "/help - Yordam",
        "/translate - Tarjima qilish (masalan: /translate salom)",
        "/dollar - Dollar kursi",
        "/ob_havo - Ob-havo holati",
    )
    await message.answer(text="\n".join(text))