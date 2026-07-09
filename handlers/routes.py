from aiogram import Router, F, Bot
from aiogram.filters import Command
from aiogram.types import Message
import asyncio

router = Router()

subscribers = set()

async def notifier(bot: Bot):
    while True:
        if subscribers:
            for user_id in list(subscribers):
                try:
                    await bot.send_message(user_id, "Ваше стандартное сообщение")
                except Exception:
                    pass
        
        await asyncio.sleep(10)

@router.message(Command("start"))
async def start(message: Message):
    await message.answer(
        "Привет \n"
        "Я могу помочь тебе с рассылкой\n\n"
        "Комманды:\n"
        "/subcribe - подписаться на уведомления\n"
        "/unsubcribe - отписка\n"
        "/subcribers - список подписчиков"
    )

@router.message(Command("subcribe"))
async def subcribe(message: Message):
    user_id = message.from_user.id

    subscribers.add(user_id)

    await message.answer("Вы подписались!")

@router.message(Command("unsubcribe"))
async def unsubcribe(message: Message):
    user_id = message.from_user.id

    subscribers.discard(user_id)

    await message.answer("Вы отписались от подписки!")

@router.message(Command("subcribers"))
async def subcribers_cmd(message: Message):
    if not subscribers:
        await message.answer("Пока никого нет")
        return

    text = "Подписчики:\n"
    for uid in subscribers:
        text += f"{uid}\n"
    await message.answer("Подписчики!")