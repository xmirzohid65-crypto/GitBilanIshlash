from aiogram import Bot
from aiogram.types import BotCommand, BotCommandScopeAllPrivateChats

async def set_default_commands(bot: Bot):
    commands = [
        BotCommand(command="start",     description="Botni ishga tushirish"),
        BotCommand(command="help",      description="Yordam"),
        BotCommand(command="translate", description="Tarjima qilish"),
        BotCommand(command="dollar",    description="Dollar kursi"),
        BotCommand(command="ob_havo",   description="Ob-havo holati"),
    ]
    await bot.set_my_commands(commands=commands, scope=BotCommandScopeAllPrivateChats())