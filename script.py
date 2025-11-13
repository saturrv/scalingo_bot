import asyncio
from aiogram import Bot, Dispatcher, F, types
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, FSInputFile
from aiogram.filters import Command

TOKEN = "8505086411:AAFc0Mqxno0NSfAJ5Nd3O45QpzdlCI7K2rg"  # ⚠️ Не держи токен открыто — всегда скрывай его!

bot = Bot(token=TOKEN)
dp = Dispatcher()


# --- Главное меню ---
def main_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="Shop 🛍️", callback_data="shop"),
        ],
        [
            InlineKeyboardButton(
                text="Reviews ✅",
                url="https://t.me/saturrshop/20"
            ),
            InlineKeyboardButton(
                text="Support 🔎",
                url="https://t.me/saturrorder"
            )
        ],
        [
            InlineKeyboardButton(
                text="Guarantee 🔄",
                url="https://t.me/your_guarantee_link_here"
            )
        ]
    ])


# --- Меню магазина ---
def shop_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="V-Bucks 💎", callback_data="vbucks"),
            InlineKeyboardButton(text="Minty ⛏", callback_data="minty")
        ],
        [
            InlineKeyboardButton(text="Fortnite Crew 🎁", callback_data="crew"),
            InlineKeyboardButton(text="Discord Nitro 🚀", callback_data="nitro")
        ],
        [
            InlineKeyboardButton(text="Netflix 🎥", callback_data="netflix"),
            InlineKeyboardButton(text="Spotify 🎧", callback_data="spotify")
        ],
        [
            InlineKeyboardButton(text="YouTube 🖥", callback_data="youtube"),
        ],
        [
            InlineKeyboardButton(text="⬅️ Back", callback_data="back")
        ]
    ])

def payment_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="Credit or Debit card", callback_data="process"),
        ],
        [
            InlineKeyboardButton(text="Crypto", callback_data="crypto"),
        ],
        [
            InlineKeyboardButton(text="Google pay", callback_data="process"),
        ],
        [
            InlineKeyboardButton(text="ApplePay", callback_data="process")
        ],
        [
            InlineKeyboardButton(text="PayPal", callback_data="process"),

        ],

        [
            InlineKeyboardButton(text="⬅️ Back", callback_data="back")
        ]
    ])

def btc_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(
                text="Support",
                url="https://t.me/saturrorder"
            )
        ],

        [
            InlineKeyboardButton(text="⬅️ Back", callback_data="back")
        ]
    ])

def eth_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(
                text="Support",
                url="https://t.me/saturrorder"
            )
        ],

        [
            InlineKeyboardButton(text="⬅️ Back", callback_data="back")
        ]
    ])

def ltc_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(
                text="Support",
                url="https://t.me/saturrorder"
            )
        ],

        [
            InlineKeyboardButton(text="⬅️ Back", callback_data="back")
        ]
    ])

def sol_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(
                text="Support",
                url="https://t.me/saturrorder"
            )
        ],

        [
            InlineKeyboardButton(text="⬅️ Back", callback_data="back")
        ]
    ])

def trx_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(
                text="Support",
                url="https://t.me/saturrorder"
            )
        ],

        [
            InlineKeyboardButton(text="⬅️ Back", callback_data="back")
        ]
    ])

def crypto_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="Btc", callback_data="btc"),
        ],
        [
            InlineKeyboardButton(text="Eth", callback_data="eth"),
        ],
        [
            InlineKeyboardButton(text="Ltc", callback_data="ltc"),
        ],
        [
            InlineKeyboardButton(text="Sol", callback_data="sol")
        ],
        [
            InlineKeyboardButton(text="Trx", callback_data="trx"),

        ],

        [
            InlineKeyboardButton(text="⬅️ Back", callback_data="back")
        ]
    ])

def five_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(
                text="Binacne",
                url="https://www.g2a.com/binance-gift-card-5-usdt-key-i10000301475014"
            )
        ],
        [
            InlineKeyboardButton(
                text="Rewarble",
                url="https://www.g2a.com/rewarble-visa-gift-card-5-usd-by-rewarble-key-global-i10000502992002"
            )
        ],
        [
            InlineKeyboardButton(
                text="Support",
                url="https://t.me/saturrorder"
            )
        ],
        [
            InlineKeyboardButton(text="⬅️ Back", callback_data="process")
        ]
    ])

def eight_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(
                text="Binacne",
                url="https://www.g2a.com/binance-gift-card-8-usdc-key-i10000337768067"
            )
        ],
        [
            InlineKeyboardButton(
                text="Rewarble",
                url="https://www.g2a.com/rewarble-visa-gift-card-8-usd-by-rewarble-key-global-i10000502992018"
            )
        ],
        [
            InlineKeyboardButton(
                text="Support",
                url="https://t.me/saturrorder"
            )
        ],
        [
            InlineKeyboardButton(text="⬅️ Back", callback_data="process")
        ]
    ])

def fifty_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(
                text="Binacne",
                url="https://www.g2a.com/binance-gift-card-15-usdt-key-i10000301475013"
            )
        ],
        [
            InlineKeyboardButton(
                text="Rewarble",
                url="https://www.g2a.com/rewarble-visa-gift-card-15-usd-by-rewarble-key-global-i10000502992012"
            )
        ],
        [
            InlineKeyboardButton(
                text="Support",
                url="https://t.me/saturrorder"
            )
        ],
        [
            InlineKeyboardButton(text="⬅️ Back", callback_data="process")
        ]
    ])

def twentyfive_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(
                text="Binacne",
                url="https://www.g2a.com/binance-gift-card-25-usdt-key-i10000301475003"
            )
        ],
        [
            InlineKeyboardButton(
                text="Rewarble",
                url="https://www.g2a.com/rewarble-visa-gift-card-25-usd-by-rewarble-key-global-i10000502992003"
            )
        ],
        [
            InlineKeyboardButton(
                text="Support",
                url="https://t.me/saturrorder"
            )
        ],
        [
            InlineKeyboardButton(text="⬅️ Back", callback_data="process")
        ]
    ])

def process_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="5$", callback_data="five"),
        ],
        [
            InlineKeyboardButton(text="8$", callback_data="eight"),
        ],
        [
            InlineKeyboardButton(text="15$", callback_data="fifty"),
        ],
        [
            InlineKeyboardButton(text="25$", callback_data="twenty"),
        ],
        [
            InlineKeyboardButton(
                text="Support",
                url="https://t.me/saturrorder"
            )
        ],
        [
            InlineKeyboardButton(text="⬅️ Back", callback_data="payment")
        ]
    ])

# --- Подменю V-Bucks ---
def vbucks_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="💎 2800 | 4.99$", callback_data="payment"),
        ],
        [
            InlineKeyboardButton(text="💎 5000 | 7.99$", callback_data="payment"),
        ],
        [
            InlineKeyboardButton(text="💎 13500 | 14.99$", callback_data="payment"),
        ],
        [
            InlineKeyboardButton(text="💎 27000 | 24.99$", callback_data="payment")
        ],
        [
            InlineKeyboardButton(
                text="How it works",
                url="https://t.me/saturrshop/2"
            ),
        ],
        [
            InlineKeyboardButton(text="⬅️ Назад", callback_data="shop")
        ]
    ])

def minty_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="⛏ Merry Minty Axe | 24,99$", callback_data="payment"),
        ],

        [
            InlineKeyboardButton(
                text="How it works",
                url="https://t.me/saturrshop/381"
            ),
        ],
        [
            InlineKeyboardButton(text="⬅️ Back", callback_data="shop")
        ]
    ])

def crew_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="🎁 Crew | 4.99$", callback_data="payment"),
        ],

        [
            InlineKeyboardButton(
                text="How it works",
                url="https://t.me/saturrorder"
            ),
        ],
        [
            InlineKeyboardButton(text="⬅️ Назад", callback_data="shop")
        ]
    ])

def nitro_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="🚀 1 Month Nitro | 4.99$", callback_data="payment"),
        ],
        [
            InlineKeyboardButton(text="🚀 12 Months Nitro | 14.99$", callback_data="payment"),
        ],

        [
            InlineKeyboardButton(text="⬅️ Back", callback_data="shop")
        ]
    ])

def netflix_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="🎥 Premium 1 month | 4.99$", callback_data="payment"),
        ],
        [
            InlineKeyboardButton(text="🎥 Premium 6 months | 14,99$", callback_data="payment"),
        ],
        [
            InlineKeyboardButton(text="🎥 Premium 12 months | 24.99$", callback_data="payment"),
        ],

        [
            InlineKeyboardButton(text="⬅️ Back", callback_data="shop")
        ]
    ])

def spotify_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="🎧Premium 6 month | 7.99$", callback_data="payment"),
        ],
        [
            InlineKeyboardButton(text="🎧Premium 12 months | 14.99$", callback_data="payment"),
        ],
        [
            InlineKeyboardButton(text="🎧Premium lifetime | 24.99$", callback_data="payment"),
        ],

        [
            InlineKeyboardButton(text="⬅️ Back", callback_data="shop")
        ]
    ])

def youtube_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="🖥 Premium 3 months | 4.99$", callback_data="payment"),
        ],
        [
            InlineKeyboardButton(text="🖥 Premium 6 months | 14.99$", callback_data="payment"),
        ],
        [
            InlineKeyboardButton(text="🖥 Premium 12 months |24.99$", callback_data="payment"),
        ],

        [
            InlineKeyboardButton(text="⬅️ Back", callback_data="shop")
        ]
    ])

# --- Команда /start ---
@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    try:
        photo = FSInputFile("banner.png")
        await message.answer_photo(
            photo=photo,
            reply_markup=main_keyboard(),
            parse_mode="HTML"
        )
    except FileNotFoundError:
        await message.answer(
            reply_markup=main_keyboard(),
            parse_mode="HTML"
        )


# --- Нажатие на кнопку "Магазин" ---
@dp.callback_query(F.data == "shop")
async def open_shop(callback: types.CallbackQuery):
    try:
        photo = FSInputFile("banner.png")
        await callback.message.edit_media(
            types.InputMediaPhoto(
                media=photo,
                parse_mode="HTML"
            ),
            reply_markup=shop_keyboard()
        )
    except FileNotFoundError:
        await callback.message.edit_caption(
            reply_markup=shop_keyboard(),
            parse_mode="HTML"
        )
    await callback.answer()


# --- Нажатие на кнопку "V-Bucks" ---
@dp.callback_query(F.data == "vbucks")
async def open_vbucks(callback: types.CallbackQuery):
    try:
        photo = FSInputFile("vbucks.png")
        await callback.message.edit_media(
            types.InputMediaPhoto(
                media=photo,
                parse_mode="HTML"
            ),
            reply_markup=vbucks_keyboard()
        )
    except FileNotFoundError:
        await callback.message.edit_caption(
            reply_markup=vbucks_keyboard(),
            parse_mode="HTML"
        )
    await callback.answer()

@dp.callback_query(F.data == "crew")
async def open_crew(callback: types.CallbackQuery):
    try:
        photo = FSInputFile("crew.jpg")
        await callback.message.edit_media(
            types.InputMediaPhoto(
                media=photo,
                parse_mode="HTML"
            ),
            reply_markup=crew_keyboard()
        )
    except FileNotFoundError:
        await callback.message.edit_caption(
            reply_markup=crew_keyboard(),
            parse_mode="HTML"
        )
    await callback.answer()

@dp.callback_query(F.data == "nitro")
async def open_nitro(callback: types.CallbackQuery):
    try:
        photo = FSInputFile("nitro.png")
        await callback.message.edit_media(
            types.InputMediaPhoto(
                media=photo,

                parse_mode="HTML"
            ),
            reply_markup=nitro_keyboard()
        )
    except FileNotFoundError:
        await callback.message.edit_caption(

            reply_markup=nitro_keyboard(),
            parse_mode="HTML"
        )
    await callback.answer()


@dp.callback_query(F.data == "youtube")
async def open_youtube(callback: types.CallbackQuery):
    try:
        photo = FSInputFile("youtube.jpg")
        await callback.message.edit_media(
            types.InputMediaPhoto(
                media=photo,
                parse_mode="HTML"
            ),
            reply_markup=youtube_keyboard()
        )
    except FileNotFoundError:
        await callback.message.edit_caption(
            reply_markup=youtube_keyboard(),
            parse_mode="HTML"
        )
    await callback.answer()

@dp.callback_query(F.data == "spotify")
async def open_spotify(callback: types.CallbackQuery):
    try:
        photo = FSInputFile("spotify.jpg")
        await callback.message.edit_media(
            types.InputMediaPhoto(
                media=photo,
                parse_mode="HTML"
            ),
            reply_markup=spotify_keyboard()
        )
    except FileNotFoundError:
        await callback.message.edit_caption(
            reply_markup=spotify_keyboard(),
            parse_mode="HTML"
        )
    await callback.answer()




@dp.callback_query(F.data == "netflix")
async def open_netflix(callback: types.CallbackQuery):
    try:
        photo = FSInputFile("netflix.jpg")
        await callback.message.edit_media(
            types.InputMediaPhoto(
                media=photo,
                parse_mode="HTML"
            ),
            reply_markup=netflix_keyboard()
        )
    except FileNotFoundError:
        await callback.message.edit_caption(
            reply_markup=netflix_keyboard(),
            parse_mode="HTML"
        )
    await callback.answer()



@dp.callback_query(F.data == "minty")
async def open_minty(callback: types.CallbackQuery):
    try:
        photo = FSInputFile("minty.jpg")
        await callback.message.edit_media(
            types.InputMediaPhoto(
                media=photo,
                parse_mode="HTML"
            ),
            reply_markup=minty_keyboard()
        )
    except FileNotFoundError:
        await callback.message.edit_caption(
            reply_markup=minty_keyboard(),
            parse_mode="HTML"
        )
    await callback.answer()



@dp.callback_query(F.data == "payment")
async def open_payment(callback: types.CallbackQuery):
    try:
        await callback.message.edit_reply_markup(
            reply_markup=payment_keyboard()
        )
    except Exception as e:
        # На случай, если сообщение без медиа и нужно изменить подпись тоже
        await callback.message.edit_caption(
            reply_markup=payment_keyboard(),
            parse_mode="HTML"
        )
    await callback.answer()



@dp.callback_query(F.data == "process")
async def open_process(callback: types.CallbackQuery):
    try:
        photo = FSInputFile("/Users/pavlodanchenko/PyCharmMiscProject/banner.png")
        await callback.message.edit_media(
            types.InputMediaPhoto(
                media=photo,
                caption="<b>Choose amount of order \n Gift card key should be sent to SUPPORT </b>",
                parse_mode="HTML"
            ),
            reply_markup=process_keyboard()
        )
    except FileNotFoundError:
        await callback.message.edit_caption(
            caption="<b>Оплата Fortnite V-Bucks 💎</b>",
            reply_markup=process_keyboard(),
            parse_mode="HTML"
        )
    await callback.answer()

    @dp.callback_query(F.data == "trx")
    async def crypto_process(callback: types.CallbackQuery):
        try:
            photo = FSInputFile("/Users/pavlodanchenko/PyCharmMiscProject/banner.png")
            await callback.message.edit_media(
                types.InputMediaPhoto(
                    media=photo,
                    caption="<b>TS2vmrwZwS21eXf45U7ryERifsvwDiSkB1</b>",
                    parse_mode="HTML"
                ),
                reply_markup=trx_keyboard()
            )
        except FileNotFoundError:
            await callback.message.edit_caption(
                caption="<b>Оплата Fortnite V-Bucks 💎</b>",
                reply_markup=trx_keyboard(),
                parse_mode="HTML"
            )
    @dp.callback_query(F.data == "sol")
    async def crypto_process(callback: types.CallbackQuery):
        try:
            photo = FSInputFile("/Users/pavlodanchenko/PyCharmMiscProject/banner.png")
            await callback.message.edit_media(
                types.InputMediaPhoto(
                    media=photo,
                    caption="<b>2peshWivgfEF3nxtcLpdnLKrnKHJE5YhNPQAewo1pLPF</b>",
                    parse_mode="HTML"
                ),
                reply_markup=sol_keyboard()
            )
        except FileNotFoundError:
            await callback.message.edit_caption(
                caption="<b>Оплата Fortnite V-Bucks 💎</b>",
                reply_markup=sol_keyboard(),
                parse_mode="HTML"
            )
    @dp.callback_query(F.data == "ltc")
    async def crypto_process(callback: types.CallbackQuery):
        try:
            photo = FSInputFile("/Users/pavlodanchenko/PyCharmMiscProject/banner.png")
            await callback.message.edit_media(
                types.InputMediaPhoto(
                    media=photo,
                    caption="<b>ltc1qyxd2vew4shm7p0z89q8yhxsg87c6cw83yz0dx0</b>",
                    parse_mode="HTML"
                ),
                reply_markup=ltc_keyboard()
            )
        except FileNotFoundError:
            await callback.message.edit_caption(
                caption="<b>Оплата Fortnite V-Bucks 💎</b>",
                reply_markup=ltc_keyboard(),
                parse_mode="HTML"
            )
        await callback.answer()
    @dp.callback_query(F.data == "eth")
    async def crypto_process(callback: types.CallbackQuery):
        try:
            photo = FSInputFile("/Users/pavlodanchenko/PyCharmMiscProject/banner.png")
            await callback.message.edit_media(
                types.InputMediaPhoto(
                    media=photo,
                    caption="<b>0xAC51650514d271a24e5F92B5A6f903C615e22Bb0</b>",
                    parse_mode="HTML"
                ),
                reply_markup=eth_keyboard()
            )
        except FileNotFoundError:
            await callback.message.edit_caption(
                caption="<b>Оплата Fortnite V-Bucks 💎</b>",
                reply_markup=eth_keyboard(),
                parse_mode="HTML"
            )
        await callback.answer()
    @dp.callback_query(F.data == "btc")
    async def crypto_process(callback: types.CallbackQuery):
        try:
            photo = FSInputFile("/Users/pavlodanchenko/PyCharmMiscProject/banner.png")
            await callback.message.edit_media(
                types.InputMediaPhoto(
                    media=photo,
                    caption="<b>bc1qs4ewudwxzuvgxh73zu35y62g3gap4hemjttf3z</b>",
                    parse_mode="HTML"
                ),
                reply_markup=btc_keyboard()
            )
        except FileNotFoundError:
            await callback.message.edit_caption(
                caption="<b>Оплата Fortnite V-Bucks 💎</b>",
                reply_markup=btc_keyboard(),
                parse_mode="HTML"
            )
        await callback.answer()

    @dp.callback_query(F.data == "crypto")
    async def crypto_process(callback: types.CallbackQuery):
        try:
            photo = FSInputFile("/Users/pavlodanchenko/PyCharmMiscProject/banner.png")
            await callback.message.edit_media(
                types.InputMediaPhoto(
                    media=photo,
                    caption="<b>Gift card key should be sent to SUPPORT </b>",
                    parse_mode="HTML"
                ),
                reply_markup=crypto_keyboard()
            )
        except FileNotFoundError:
            await callback.message.edit_caption(
                caption="<b>Оплата Fortnite V-Bucks 💎</b>",
                reply_markup=crypto_keyboard(),
                parse_mode="HTML"
            )
        await callback.answer()

    @dp.callback_query(F.data == "twenty")
    async def twenty_process(callback: types.CallbackQuery):
        try:
            photo = FSInputFile("/Users/pavlodanchenko/PyCharmMiscProject/banner.png")
            await callback.message.edit_media(
                types.InputMediaPhoto(
                    media=photo,
                    caption="<b>Gift card key should be sent to SUPPORT </b>",
                    parse_mode="HTML"
                ),
                reply_markup=twentyfive_keyboard()
            )
        except FileNotFoundError:
            await callback.message.edit_caption(
                caption="<b>Оплата Fortnite V-Bucks 💎</b>",
                reply_markup=twentyfive_keyboard(),
                parse_mode="HTML"
            )
        await callback.answer()

    @dp.callback_query(F.data == "fifty")
    async def fifty_process(callback: types.CallbackQuery):
        try:
            photo = FSInputFile("/Users/pavlodanchenko/PyCharmMiscProject/banner.png")
            await callback.message.edit_media(
                types.InputMediaPhoto(
                    media=photo,
                    caption="<b>Gift card key should be sent to SUPPORT </b>",
                    parse_mode="HTML"
                ),
                reply_markup=fifty_keyboard()
            )
        except FileNotFoundError:
            await callback.message.edit_caption(
                caption="<b>Оплата Fortnite V-Bucks 💎</b>",
                reply_markup=five_keyboard(),
                parse_mode="HTML"
            )
        await callback.answer()

    @dp.callback_query(F.data == "eight")
    async def eight_process(callback: types.CallbackQuery):
        try:
            photo = FSInputFile("/Users/pavlodanchenko/PyCharmMiscProject/banner.png")
            await callback.message.edit_media(
                types.InputMediaPhoto(
                    media=photo,
                    caption="<b>Gift card key should be sent to SUPPORT </b>",
                    parse_mode="HTML"
                ),
                reply_markup=eight_keyboard()
            )
        except FileNotFoundError:
            await callback.message.edit_caption(
                caption="<b>Оплата Fortnite V-Bucks 💎</b>",
                reply_markup=eight_keyboard(),
                parse_mode="HTML"
            )
        await callback.answer()

    @dp.callback_query(F.data == "five")
    async def five_process(callback: types.CallbackQuery):
        try:
            photo = FSInputFile("/Users/pavlodanchenko/PyCharmMiscProject/banner.png")
            await callback.message.edit_media(
                types.InputMediaPhoto(
                    media=photo,
                    caption="<b>Gift card key should be sent to SUPPORT </b>",
                    parse_mode="HTML"
                ),
                reply_markup=five_keyboard()
            )
        except FileNotFoundError:
            await callback.message.edit_caption(
                caption="<b>Оплата Fortnite V-Bucks 💎</b>",
                reply_markup=five_keyboard(),
                parse_mode="HTML"
            )
        await callback.answer()



# --- Нажатие на "Назад" ---
@dp.callback_query(F.data == "back")
async def go_back(callback: types.CallbackQuery):
    try:
        photo = FSInputFile("/Users/pavlodanchenko/PyCharmMiscProject/banner.png")
        await callback.message.edit_media(
            types.InputMediaPhoto(
                media=photo,
                parse_mode="HTML"
            ),
            reply_markup=main_keyboard()
        )
    except FileNotFoundError:
        await callback.message.edit_caption(
            reply_markup=main_keyboard(),
            parse_mode="HTML"
        )
    await callback.answer()


# --- Запуск ---
async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
