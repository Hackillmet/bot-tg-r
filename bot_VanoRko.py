import asyncio
import html
import logging
import os

from aiogram import Bot, Dispatcher, F
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.filters import CommandStart
from aiogram.types import Message

# Токен берётся из переменной окружения BOT_TOKEN (выдаёт @BotFather).
BOT_TOKEN = "9009116909:AAESTwADQFbcmS2-i85Hp5e2CLSqWz6kLw4"


# Необязательно: твой Telegram ID (узнать можно у @userinfobot).
# Если указан, бот будет присылать тебе уведомление, когда кто-то напишет ГАЙД.
ADMIN_ID = int(os.getenv("ADMIN_ID", "0"))

CODE_WORD = "гайд"
CONTACT = "@doianzai"  # аккаунт, куда нужно писать кодовое слово

dp = Dispatcher()


@dp.message(CommandStart())
async def cmd_start(message: Message):
    # Имя берём из профиля Telegram, экранируем на случай спецсимволов
    name = html.escape(message.from_user.first_name or "друг")

    await message.answer(
        f"Шалом, {name}! 👋\n\n"
        "Меня зовут Иван, я занимаюсь РКО и партнёрскими программами.\n"
        f"Если интересно — пиши кодовое слово <b>ГАЙД</b> сюда: {CONTACT}, "
        "и я объясню, что и как."
    )


@dp.message(F.text.strip().lower().contains(CODE_WORD))
async def code_word(message: Message, bot: Bot):
    user = message.from_user
    name = html.escape(user.first_name or "друг")

    # Ответ человеку — текст замени на свой
    await message.answer(
        f"Отлично, {name}! 🔥\n\n"
        f"Напиши мне лично: {CONTACT} — и я расскажу всё подробно."
    )

    # Уведомление тебе, чтобы ты не пропустил заинтересованного
    if ADMIN_ID:
        username = f"@{user.username}" if user.username else "без username"
        await bot.send_message(
            ADMIN_ID,
            f"🔔 Новый интерес: <a href=\"tg://user?id={user.id}\">{name}</a> "
            f"({username}, id: <code>{user.id}</code>) написал кодовое слово.",
        )


async def main():
    logging.basicConfig(level=logging.INFO)
    bot = Bot(
        token=BOT_TOKEN,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML),
    )
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())