from telebot import TeleBot, types
import re
from telebot.types import Message, BotCommand
from button import (
    main_menu, oddiy_menu, qimmat_menu,
    gentra_colors, gentra_years,
    cobalt_colors, cobalt_years,
    tesla_colors, bmw_colors, qimmat_years,
    phone_number_menu
)

TOKEN = ""  # Bu yerga tokeningizni qo'ying, Diyorbek aka!
bot = TeleBot(TOKEN)

ADMIN_ID = 123456789
users = set()


user_data = {}

bot.set_my_commands([
    BotCommand("start", "Botni ishga tushirish")
])

def send_features_menu(chat_id, car_name):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)

    btn_rang = types.KeyboardButton("rang")
    btn_yil = types.KeyboardButton("yil")
    btn_narh = types.KeyboardButton("narh")
    btn_orqaga = types.KeyboardButton("⬅️ Orqaga")
    btn_home = types.KeyboardButton("🏠 Asosiy menyu")

    markup.row(btn_rang, btn_yil, btn_narh)
    markup.row(btn_orqaga, btn_home)
    data = user_data.get(chat_id, {})
    status = (
        f"🚗 **{car_name}** bo'limi.\n"
        f"Iltimos, quyidagi xususiyatlarni to'ldiring:\n\n"
        f"💰 Narxi: {data.get('narh') or '❌ Tanlanmagan'}\n"
        f"🎨 Rangi: {data.get('rang') or '❌ Tanlanmagan'}\n"
        f"📅 Yili: {data.get('yil') or '❌ Tanlanmagan'}\n\n"
        f"Qaysi xususiyatni kiritmoqchisiz?"
    )

    bot.send_message(chat_id, status, reply_markup=markup, parse_mode="Markdown")


@bot.message_handler(commands=["start"])
def car(message: Message):
    users.add(message.chat.id)
    if message.chat.id in user_data:
        del user_data[message.chat.id]

    if message.chat.id == ADMIN_ID:
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        markup.add("🚗 Mashinalar menyusi", "📊 Statistika")
        markup.add("📢 Foydalanuvchilarga xabar yuborish")
        bot.send_message(message.chat.id, "Assalomu aleykum, Admin!", reply_markup=markup)
    else:
        bot.send_message(message.chat.id, "Assalomu aleykum avto salonga xush kelibsiz!!!", reply_markup=main_menu())


@bot.message_handler(func=lambda message: message.chat.id == ADMIN_ID and message.text == "📊 Statistika")
def admin_stat(message):
    bot.send_message(ADMIN_ID, f"👥 Foydalanuvchilar: {len(users)}")


@bot.message_handler(func=lambda message: message.text in ["Oddiy", "🚗 Mashinalar menyusi"])
def show_oddiy(message: Message):
    bot.send_message(message.chat.id, "O'zbekiston mashinalar bo'limi", reply_markup=oddiy_menu())


@bot.message_handler(func=lambda message: message.text == "Qimmat")
def show_qimmat(message: Message):
    bot.send_message(message.chat.id, "Chet el mashinalar bo'limi", reply_markup=qimmat_menu())


@bot.message_handler(func=lambda message: message.text in ["⬅️ Orqaga", "🏠 Asosiy menyu"])
def back_to_start(message: Message):
    car(message)


@bot.message_handler(func=lambda message: message.text in ["Gentra", "Cobalt", "Tesla", "BMW"])
def car_select(message: Message):
    car_name = message.text
    user_data[message.chat.id] = {"car": car_name, "narh": None, "rang": None, "yil": None}
    send_features_menu(message.chat.id, car_name)


@bot.message_handler(func=lambda message: message.text in ["rang", "yil", "narh"])
def handle_feature_selection(message: Message):
    chat_id = message.chat.id
    if chat_id not in user_data:
        bot.send_message(chat_id, "Iltimos, avval mashina tanlang.", reply_markup=main_menu())
        return

    car_name = user_data[chat_id]["car"]
    feature = message.text

    if feature == "narh":
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        if car_name == "Gentra":
            markup.add("13.000$", "15.500$")
        elif car_name == "Cobalt":
            markup.add("12000$", "14.500$")
        elif car_name == "Tesla":
            markup.add("35.000$", "55.000$")
        elif car_name == "BMW":
            markup.add("45.000$", "60.000$")
        markup.add("⬅️ Orqaga")
        bot.send_message(chat_id, f"{car_name} narxini tanlang:", reply_markup=markup)
        bot.register_next_step_handler(message, save_narh)

    elif feature == "rang":
        if car_name == "Gentra":
            markup = gentra_colors()
        elif car_name == "Cobalt":
            markup = cobalt_colors()
        elif car_name == "Tesla":
            markup = tesla_colors()
        elif car_name == "BMW":
            markup = bmw_colors()
        bot.send_message(chat_id, f"{car_name} rangini tanlang:", reply_markup=markup)
        bot.register_next_step_handler(message, save_rang)

    elif feature == "yil":
        if car_name in ["Gentra", "Cobalt"]:
            markup = gentra_years() if car_name == "Gentra" else cobalt_years()
        else:
            markup = qimmat_years()
        bot.send_message(chat_id, f"{car_name} yilini tanlang:", reply_markup=markup)
        bot.register_next_step_handler(message, save_yil)



def save_narh(message: Message):
    chat_id = message.chat.id
    if message.text == "⬅️ Orqaga":
        send_features_menu(chat_id, user_data[chat_id]["car"])
        return

    car_name = user_data[chat_id]["car"]
    user_text = message.text.strip()
    valid_prices = {
        "Gentra": ["13.000$", "15.500$"],
        "Cobalt": ["12000$", "14.500$"],
        "Tesla": ["35.000$", "55.000$"],
        "BMW": ["45.000$", "60.000$"]
    }
    if user_text in valid_prices.get(car_name, []):
        user_data[chat_id]["narh"] = user_text
        check_and_forward(message)
    else:
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        for price in valid_prices.get(car_name, []):
            markup.add(price)
        markup.add("⬅️ Orqaga")

        bot.send_message(
            chat_id,
            "⚠️ Iltimos, faqat tugmadagi narxlardan birini tanlang!",
            reply_markup=markup
        )
        bot.register_next_step_handler(message, save_narh)


def save_rang(message: Message):
    chat_id = message.chat.id
    if message.text == "⬅️ Orqaga":
        send_features_menu(chat_id, user_data[chat_id]["car"])
        return

    car_name = user_data[chat_id]["car"]
    user_text = message.text.strip()

    valid_colors = {
        "Gentra": ["Oq(White)", "Qora(Black)"],
        "Cobalt": ["Oq(Cobalt)", "Kulrang(Cobalt)"],
        "Tesla": ["Oq (Tesla)", "Qizil (Tesla)"],
        "BMW": ["To'q ko'k (BMW)", "Qora (BMW)"]
    }

    if user_text in valid_colors.get(car_name, []):
        user_data[chat_id]["rang"] = user_text
        check_and_forward(message)
    else:
        if car_name == "Gentra":
            markup = gentra_colors()
        elif car_name == "Cobalt":
            markup = cobalt_colors()
        elif car_name == "Tesla":
            markup = tesla_colors()
        elif car_name == "BMW":
            markup = bmw_colors()

        bot.send_message(
            chat_id,
            "⚠️ Kechirasiz, bizda bunday rang mavjud emas. Faqat tugmalardan foydalaning!",
            reply_markup=markup
        )
        bot.register_next_step_handler(message, save_rang)


def save_yil(message: Message):
    chat_id = message.chat.id
    if message.text == "⬅️ Orqaga":
        send_features_menu(chat_id, user_data[chat_id]["car"])
        return

    car_name = user_data[chat_id]["car"]
    user_text = message.text.strip()
    if car_name == "Gentra":
        valid_years = ["2022", "2026"]
    elif car_name == "Cobalt":
        valid_years = ["2023", "2026"]
    else:
        valid_years = ["2024", "2025"]

    if user_text in valid_years:
        user_data[chat_id]["yil"] = user_text
        check_and_forward(message)
    else:
        if car_name == "Gentra":
            markup = gentra_years()
        elif car_name == "Cobalt":
            markup = cobalt_years()
        else:
            markup = qimmat_years()

        bot.send_message(
            chat_id,
            "⚠️ Noto'g'ri yil kiritildi. Iltimos, tugmadagi yillardan birini tanlang!",
            reply_markup=markup
        )
        bot.register_next_step_handler(message, save_yil)


def check_and_forward(message: Message):
    chat_id = message.chat.id
    data = user_data[chat_id]
    if data["narh"] and data["rang"] and data["yil"]:
        bot.send_message(
            chat_id,
            "🎉 Hamma xususiyatlar tanlandi!\nBuyurtmani yakunlash uchun telefon raqamingizni yuboring 👇",
            reply_markup=phone_number_menu()
        )
        bot.register_next_step_handler(message, buyurtmani_yakunlash)
    else:
        send_features_menu(chat_id, data["car"])


def buyurtmani_yakunlash(message: Message):
    chat_id = message.chat.id
    if message.text == "🏠 Asosiy menyu": return car(message)

    if chat_id not in user_data:
        return car(message)

    data = user_data[chat_id]
    phone = None

    if message.content_type == 'contact':
        phone = message.contact.phone_number
    elif message.content_type == 'text':
        clean_phone = re.sub(r'[^\d]', '', message.text)
        uzb_regex = r"^(998)?(33|88|90|91|93|94|95|97|98|99|50|70|77|20|22)\d{7}$"

        if re.match(uzb_regex, clean_phone):
            phone = '+' + clean_phone if clean_phone.startswith('998') else '+998' + clean_phone
        else:
            bot.send_message(
                chat_id,
                "⚠️ **Xato format!**\n\nIltimos, raqamni namunadagidek kiriting:\n👉 `+998901234567`",
                reply_markup=phone_number_menu(),
                parse_mode="Markdown"
            )
            bot.register_next_step_handler(message, buyurtmani_yakunlash)
            return
    else:
        bot.send_message(chat_id, "Iltimos, raqamingizni yozing yoki tugmani bosing!")
        bot.register_next_step_handler(message, buyurtmani_yakunlash)
        return

    if phone:
        name = message.from_user.first_name
        final_text = (
            f"✅ RAHMAT {name.upper()}, BUYURTMANGIZ QABUL QILINDI!\n\n"
            f"🚗 Mashina: **{data['car']}**\n💰 Narxi: {data['narh']}\n🎨 Rangi: {data['rang']}\n📅 Yili: {data['yil']}\n"
            f"📞 Tel: {phone}\n\nMenejerimiz tez orada bog'lanadi, tashakkur😘!"
        )
        bot.send_message(chat_id, final_text, reply_markup=main_menu(), parse_mode="Markdown")

        admin_text = (
            f"⚡️ **YANGI BUYURTMA KELDI!**\n━━━━━━━━━━━━━━━\n"
            f"👤 **Mijoz:** {name}\n📞 **Tel:** `{phone}`\n"
            f"🚗 **Mashina:** {data['car']}\n💰 **Narxi:** {data['narh']}\n"
            f"🎨 **Rangi:** {data['rang']}\n📅 **Yili:** {data['yil']}"
        )
        bot.send_message(ADMIN_ID, admin_text, parse_mode="Markdown")
        del user_data[chat_id]


@bot.message_handler(func=lambda message: True)
def handle_unknown(message: Message):
    bot.send_message(
        message.chat.id,
        "⚠️ Kechirasiz, siz yozgan so'z bo'yicha ma'lumot topilmadi.\nIltimos, menyu tugmalaridan foydalaning!",
        reply_markup=main_menu()
    )


if __name__ == '__main__':
    bot.infinity_polling()