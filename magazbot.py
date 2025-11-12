import logging
from aiogram import Bot, Dispatcher, types
from aiogram.utils import executor

API_TOKEN = '8374405088:AAF9cA1YYCVeO5zCDrw1-JrHBRPluCCcfvc'


logging.basicConfig(level=logging.INFO)


bot = Bot(token=API_TOKEN)
dp = Dispatcher(bot)


@dp.message_handler(commands=['start'])
async def send_keyboard(message: types.Message):
    keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True)
    buttons = ["Продавец", "Создатель", "Кого не обслуживаем", "Правила пользования"]
    keyboard.add(*buttons)
    
    await message.answer("Дым белый - 350р штука.\nДым синий - 400р штука.\nДым зеленый - 400р штука.\nесли заинтересованы - напишите продавцу, он обозначит время и место встречи.", reply_markup=keyboard)


@dp.message_handler(lambda message: message.text in ["Продавец", "Создатель", "Кого не обслуживаем", "Правила пользования"])
async def handle_response(message: types.Message):
    if message.text == "Продавец":
        await message.answer("@use_radmin")
    elif message.text == "Создатель":
        await message.answer("bot by: @lubluchay94")
    elif message.text == "Кого не обслуживаем":
        await message.answer("Террористов, убийц, пьяниц, наркоманов. И помните, не используйте наши дымовые шашки в общественных местах, пожалуйста.")
    elif message.text == "Правила пользования":
        await message.answer("Будьте осторожны, шашки сильно нагреваются!")


if __name__ == '__main__':
    executor.start_polling(dp, skip_updates=True)
