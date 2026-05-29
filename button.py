from telebot.types import ReplyKeyboardMarkup, KeyboardButton


def main_menu():
    markup = ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    btn1 = KeyboardButton("Oddiy")
    btn2 = KeyboardButton("Qimmat")
    markup.add(btn1, btn2)
    return markup


def oddiy_menu():
    markup = ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    btn1 = KeyboardButton("Gentra")
    btn2 = KeyboardButton("Cobalt")
    back = KeyboardButton("⬅️ Orqaga")
    markup.add(btn1, btn2, back)
    return markup


def qimmat_menu():
    markup = ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    btn1 = KeyboardButton("BMW")
    btn2 = KeyboardButton("Tesla")
    back = KeyboardButton("⬅️ Orqaga")
    markup.add(btn1, btn2, back)
    return markup


def gentra_detail_menu():
    markup = ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    markup.add(KeyboardButton("Narxi"), KeyboardButton("Rangi"), KeyboardButton("Yili"))
    markup.add(KeyboardButton("⬅️ Orqaga"), KeyboardButton("🏠 Asosiy menyu"))
    return markup


def gentra_price_menu():
    markup = ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    markup.add(KeyboardButton("13.000$"), KeyboardButton("15.500$"))
    markup.add(KeyboardButton("⬅️ Orqaga"), KeyboardButton("🏠 Asosiy menyu"))
    return markup


def gentra_colors():
    markup = ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    markup.add(KeyboardButton("Oq(White)"), KeyboardButton("Qora(Black)"))
    markup.add(KeyboardButton("⬅️ Orqaga"), KeyboardButton("🏠 Asosiy menyu"))
    return markup



def gentra_years():
    markup = ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    markup.add(KeyboardButton("2022"), KeyboardButton("2026"))
    markup.add(KeyboardButton("⬅️ Orqaga"), KeyboardButton("🏠 Asosiy menyu"))
    return markup


def phone_number_menu():
    markup = ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
    btn = KeyboardButton("📱 Telefon raqamni yuborish", request_contact=True)
    markup.add(btn)
    markup.add(KeyboardButton("⬅️ Orqaga"), KeyboardButton("🏠 Asosiy menyu"))
    return markup

# Cobalt qismi uchun

def cobalt_detail_menu():
    markup = ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    markup.add(KeyboardButton("Narxi"), KeyboardButton("Rangi"), KeyboardButton("Yili"))
    markup.add(KeyboardButton("⬅️ Orqaga"))
    return markup

def cobalt_price_menu():
    markup = ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    markup.add(KeyboardButton("12000$"), KeyboardButton("14.500$"))
    markup.add(KeyboardButton("⬅️ Orqaga"), KeyboardButton("🏠 Asosiy menyu"))
    return markup


def cobalt_colors():
    markup = ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    markup.add(KeyboardButton("Oq(Cobalt)"), KeyboardButton("Kulrang(Cobalt)"))
    markup.add(KeyboardButton("⬅️ Orqaga"), KeyboardButton("🏠 Asosiy menyu"))
    return markup


def cobalt_years():
    markup = ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    markup.add(KeyboardButton("2023"), KeyboardButton("2026"))
    markup.add(KeyboardButton("⬅️ Orqaga"), KeyboardButton("🏠 Asosiy menyu"))
    return markup




# BMW qismi uchun

def bmw_price_menu():
    markup = ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    markup.add(KeyboardButton("45.000$"), KeyboardButton("60.000$"))
    markup.add(KeyboardButton("⬅️ Orqaga"), KeyboardButton("🏠 Asosiy menyu"))
    return markup

def bmw_colors():
    markup = ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    markup.add(KeyboardButton("To'q ko'k (BMW)"), KeyboardButton("Qora (BMW)"))
    markup.add(KeyboardButton("⬅️ Orqaga"), KeyboardButton("🏠 Asosiy menyu"))
    return markup

# Tesla qismi uchun


def tesla_price_menu():
    markup = ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    markup.add(KeyboardButton("35.000$"), KeyboardButton("55.000$"))
    markup.add(KeyboardButton("⬅️ Orqaga"), KeyboardButton("🏠 Asosiy menyu"))
    return markup

def tesla_colors():
    markup = ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    markup.add(KeyboardButton("Oq (Tesla)"), KeyboardButton("Qizil (Tesla)"))
    markup.add(KeyboardButton("⬅️ Orqaga"), KeyboardButton("🏠 Asosiy menyu"))
    return markup


def qimmat_years():
    markup = ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    markup.add(KeyboardButton("2024"), KeyboardButton("2025"))
    markup.add(KeyboardButton("⬅️ Orqaga"), KeyboardButton("🏠 Asosiy menyu"))
    return markup










