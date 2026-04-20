import telebot
from telebot import types

# ضع توكن البوت الخاص بك هنا
API_TOKEN = '8462134135:AAHc9koc64SMrHeXDR3mWQf2tL10_IhwyyI'
bot = telebot.TeleBot(API_TOKEN)

# معرف قناة التليجرام للتحقق (يجب أن يكون البوت مشرفاً فيها)
CHANNEL_ID = "@ddev8"

# هنا تضع الـ File ID الخاص بملف الانستقرام بعد ما تحصل عليه
# مؤقتاً سأضع قيمة تجريبية، سأعلمك كيف تحصل على القيمة الحقيقية بالأسفل
INSTAGRAM_IPA_ID = "BQACAgEAAxkBAAMEaeajZ4i0cNswchbhvckEdNGDi90AAqIJAAIjVDlHubGmbw5wBa47BA"

def check_sub(user_id):
    try:
        member = bot.get_chat_member(CHANNEL_ID, user_id)
        if member.status in ['member', 'administrator', 'creator']:
            return True
        return False
    except:
        return False

# كود بسيط للحصول على File ID (أرسل الملف للبوت وسيعطيك الـ ID)
@bot.message_handler(content_types=['document'])
def handle_docs(message):
    file_id = message.document.file_id
    bot.reply_to(message, f"هذا هو الـ ID الخاص بالملف، انسخه وضعه في الكود:\n\n`{file_id}`", parse_mode="Markdown")

@bot.message_handler(commands=['start'])
def start(message):
    user_id = message.from_user.id
    if check_sub(user_id):
        show_language_selection(message.chat.id)
    else:
        markup = types.InlineKeyboardMarkup(row_width=1)
        btn_tele = types.InlineKeyboardButton("Subscribe to Telegram", url="https://t.me/ddev8")
        btn_yt = types.InlineKeyboardButton("Subscribe to Youtube", url="https://youtube.com/@devinstagram")
        btn_done = types.InlineKeyboardButton("Verify Subscription ✅", callback_data="verify_sub")
        markup.add(btn_tele, btn_yt, btn_done)
        bot.send_message(message.chat.id, "⚠️ يجب عليك الاشتراك في القنوات أولاً لتتمكن من استخدام البوت:", reply_markup=markup)

def show_language_selection(chat_id):
    markup = types.InlineKeyboardMarkup()
    btn_ar = types.InlineKeyboardButton("العربية 🇸🇦", callback_data="lang_ar")
    btn_en = types.InlineKeyboardButton("English 🇺🇸", callback_data="lang_en")
    markup.add(btn_ar, btn_en)
    bot.send_message(chat_id, "الرجاء اختيار اللغة / Please choose language:", reply_markup=markup)

@bot.callback_query_handler(func=lambda call: True)
def callback_query(call):
    if call.data == "verify_sub":
        if check_sub(call.from_user.id):
            bot.answer_callback_query(call.id, "تم التحقق!")
            show_language_selection(call.message.chat.id)
        else:
            bot.answer_callback_query(call.id, "لم تشترك في القناة بعد! ❌", show_alert=True)

    elif call.data.startswith("lang_"):
        lang = call.data.split("_")[1]
        show_main_menu(call.message.chat.id, lang)
    
    elif call.data == "send_ipa":
        if INSTAGRAM_IPA_ID == "ضع_هنا_رقم_الملف":
            bot.answer_callback_query(call.id, "خطأ: لم يتم رفع ملف الـ IPA في الكود بعد.", show_alert=True)
        else:
            bot.send_document(call.message.chat.id, INSTAGRAM_IPA_ID, caption="تفضل، ملف Instagram Dev | IPA جاهز للتحميل 📥")

def show_main_menu(chat_id, lang):
    markup = types.InlineKeyboardMarkup(row_width=1)
    
    if lang == "ar":
        msg = "قائمة التحميلات المتاحة:"
        b1 = types.InlineKeyboardButton("شهادة الايفون 📄", url="https://github.com/dns-khoindvn/top-country-stats/releases/download/DNS/khoindvn.io.vn.mobileconfig")
        b2 = types.InlineKeyboardButton("Ksign 🛠", url="https://api.khoindvn.io.vn/1TVLIL")
        b3 = types.InlineKeyboardButton("Instagram Dev | IPA 📦", callback_data="send_ipa")
        b4 = types.InlineKeyboardButton("شراء نسخة انستقرام بلس (شهادة خاصة) ⭐️", url="https://t.me/iidevv")
    else:
        msg = "Available Downloads:"
        b1 = types.InlineKeyboardButton("iPhone Certificate 📄", url="https://github.com/dns-khoindvn/top-country-stats/releases/download/DNS/khoindvn.io.vn.mobileconfig")
        b2 = types.InlineKeyboardButton("Ksign 🛠", url="https://api.khoindvn.io.vn/1TVLIL")
        b3 = types.InlineKeyboardButton("Instagram Dev | IPA 📦", callback_data="send_ipa")
        b4 = types.InlineKeyboardButton("Buy Instagram Plus (Private Cert) ⭐️", url="https://t.me/iidevv")

    markup.add(b1, b2, b3, b4)
    bot.send_message(chat_id, msg, reply_markup=markup)

bot.polling()