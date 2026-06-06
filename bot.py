from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ConversationHandler, ContextTypes, filters, CallbackQueryHandler

TOKEN = "8250404876:AAHnP9KsFkr7N_vCpltbXAwtJHsWUd3JClY"
ADMIN_ID = 1511846423
CARD_NUMBER = "6104338687395679"
CARD_OWNER = "hanieh sahebozzamani"
JOURNAL_LINK = "https://t.me/+CVkz5moNZmQ3MGM8"
CHANNEL_ID = "@cell_saga"

(SELECT_COURSE, FNAME, LNAME, LATIN_NAME, MELLI, BIRTH, TAHSILI, RESHTE, EMAIL, PHONE, DANESHGAH, AMTIAZ, FICHE) = range(13)

COURSE_INFO = {
    "1": {
        "name": "ژورنال کلاب",
        "price": "رایگان",
        "needs_payment": False,
        "desc": (
            "📚 ژورنال کلاب سل ساگا\n\n"
            "هر از گاهی لینک جلسات در گروه قرار میگیره\n"
            "ظرفیت هر جلسه: 20 نفر\n\n"
            "💰 هزینه: رایگان"
        ),
        "sarfasl": (
            "📌 سرفصل‌های ژورنال کلاب:\n\n"
            "• بررسی جدیدترین مقالات علوم زیستی\n"
            "• تقویت مهارت تحلیل و ارائه مقاله\n"
            "• گسترش ارتباطات علمی\n"
            "• موضوعات متنوع بیولوژی سلولی و مولکولی"
        ),
        "back": "menu_journal",
    },
    "2": {
        "name": "کارگاه آشنایی با مقالات",
        "price": "100,000 تومان",
        "needs_payment": True,
        "desc": (
            "🔬 کارگاه آشنایی با انواع مقالات و مقاله‌خوانی\n"
            "🏛 دانشگاه علوم پزشکی تهران\n\n"
            "📅 تاریخ: جمعه ۸ خرداد\n"
            "🖥 نحوه برگزاری: آنلاین\n"
            "👥 ظرفیت محدود\n\n"
            "💰 هزینه: 100,000 تومان"
        ),
        "sarfasl": (
            "📌 سرفصل‌های کارگاه:\n\n"
            "• آشنایی با انواع مقالات علمی و کاربرد هرکدام\n"
            "• معرفی ساختار استاندارد مقالات (IMRAD)\n"
            "• آموزش نکات مهم در تحلیل و بررسی مقاله\n"
            "• جستجوی اصولی در پایگاه‌های معتبر علمی\n"
            "• انتخاب کلیدواژه مناسب\n"
            "• ارزیابی اعتبار مقالات و نحوه استناد"
        ),
        "back": "menu_kargah",
    },
    "3": {
        "name": "کارگاه از ایده تا پروپوزال",
        "price": "500,000 تومان",
        "needs_payment": True,
        "desc": (
            "🔬 کارگاه از ایده تا پروپوزال‌نویسی\n"
            "🏛 دانشگاه علوم پزشکی تهران\n\n"
            "📅 تاریخ: ۲۲ خرداد\n"
            "🖥 نحوه برگزاری: آنلاین\n"
            "👥 ظرفیت محدود\n\n"
            "💰 هزینه: 500,000 تومان"
        ),
        "sarfasl": (
            "📌 سرفصل‌های کارگاه:\n\n"
            "• آشنایی با اصول و مبانی پژوهش علمی\n"
            "• انتخاب و ارزیابی موضوع تحقیق\n"
            "• تدوین سوال و فرضیه پژوهش\n"
            "• نگارش بیان مسئله و اهمیت تحقیق\n"
            "• تعیین اهداف و متغیرهای مطالعه\n"
            "• آشنایی با ساختار استاندارد پروپوزال\n"
            "• روش‌شناسی پژوهش و طراحی مطالعه\n"
            "• خطاهای رایج در پروپوزال‌نویسی"
        ),
        "back": "menu_kargah",
    },
    "4": {
        "name": "کارگاه استخراج و کشت سلولی",
        "price": "5,000,000 تومان",
        "needs_payment": True,
        "desc": (
            "🔬 کارگاه استخراج و کشت سلولی\n"
            "🏛 دانشگاه علوم پزشکی تهران\n\n"
            "📅 تاریخ: ۱۳ الی ۱۵ خرداد\n"
            "🏢 نحوه برگزاری: حضوری\n"
            "👥 ظرفیت محدود\n"
            "🎓 همراه با مدرک معتبر و امتیاز بازآموزی\n\n"
            "💰 هزینه: 5,000,000 تومان"
        ),
        "sarfasl": (
            "📌 سرفصل‌های کارگاه:\n\n"
            "• اصول پایه و مفاهیم ضروری کشت سلول\n"
            "• آشنایی با تجهیزات آزمایشگاهی\n"
            "• اصول کار آسپتیک و استریل‌کاری\n"
            "• انواع محیط‌های کشت و سرم‌ها\n"
            "• تشخیص و پیشگیری از آلودگی‌ها\n"
            "• پاساژ سلولی با فلاسک T25 و T75\n"
            "• انجماد، نگهداری و احیای سلول‌ها"
        ),
        "back": "menu_kargah",
    },
}

async def check_membership(user_id, context):
    try:
        member = await context.bot.get_chat_member(CHANNEL_ID, user_id)
        return member.status in ["member", "administrator", "creator"]
    except:
        return False

async def show_main_menu(message, edit=False):
    keyboard = InlineKeyboardMarkup([
        [InlineKeyboardButton("🔬 کارگاه‌های سل ساگا", callback_data="menu_kargah")],
        [InlineKeyboardButton("📚 ژورنال کلاب", callback_data="menu_journal")],
        [InlineKeyboardButton("🎥 وبینارها", callback_data="menu_webinar")],
    ])
    text = "🧬 به سل ساگا خوش اومدین!\nلطفا یکی از بخش‌ها رو انتخاب کنید:"
    if edit:
        await message.edit_text(text=text, reply_markup=keyboard)
    else:
        await message.reply_text(text=text, reply_markup=keyboard)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.message.from_user.id
    is_member = await check_membership(user_id, context)
    if not is_member:
        keyboard = InlineKeyboardMarkup([
            [InlineKeyboardButton("عضویت در کانال سل ساگا 🧬", url="https://t.me/cell_saga")],
            [InlineKeyboardButton("عضو شدم ✅", callback_data="check_join")],
        ])
        await update.message.reply_text(
            "سلام! 👋\nبرای استفاده از ربات ابتدا باید در کانال سل ساگا عضو بشید 🧬",
            reply_markup=keyboard
        )
        return SELECT_COURSE
    await show_main_menu(update.message)
    return SELECT_COURSE

async def check_join(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    is_member = await check_membership(query.from_user.id, context)
    if not is_member:
        await query.answer("هنوز عضو کانال نشدید!", show_alert=True)
        return SELECT_COURSE
    await show_main_menu(query.message)
    return SELECT_COURSE

async def menu_kargah(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    keyboard = InlineKeyboardMarkup([
        [InlineKeyboardButton("🔬 کارگاه آشنایی با مقالات", callback_data="course_2")],
        [InlineKeyboardButton("🔬 کارگاه از ایده تا پروپوزال", callback_data="course_3")],
        [InlineKeyboardButton("🔬 کارگاه استخراج و کشت سلولی", callback_data="course_4")],
        [InlineKeyboardButton("🔙 بازگشت", callback_data="back_main")],
    ])
    await query.message.edit_text(text="🔬 کارگاه‌های سل ساگا\nیکی را انتخاب کنید:", reply_markup=keyboard)
    return SELECT_COURSE

async def menu_journal(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    keyboard = InlineKeyboardMarkup([
        [InlineKeyboardButton("📚 ژورنال کلاب", callback_data="course_1")],
        [InlineKeyboardButton("🔙 بازگشت", callback_data="back_main")],
    ])
    await query.message.edit_text(text="📚 ژورنال کلاب سل ساگا:", reply_markup=keyboard)
    return SELECT_COURSE

async def menu_webinar(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    keyboard = InlineKeyboardMarkup([
        [InlineKeyboardButton("🎥 وبینار CRISPR - به زودی", callback_data="course_5")],
        [InlineKeyboardButton("🔙 بازگشت", callback_data="back_main")],
    ])
    await query.message.edit_text(text="🎥 وبینارهای سل ساگا:", reply_markup=keyboard)
    return SELECT_COURSE

async def back_main(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    await show_main_menu(query.message, edit=True)
    return SELECT_COURSE

async def select_course(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    course_id = query.data.split("_")[1]

    if course_id == "5":
        keyboard = InlineKeyboardMarkup([[InlineKeyboardButton("🔙 بازگشت", callback_data="menu_webinar")]])
        await query.message.edit_text(text="🎥 این وبینار به زودی برگزار میشه!\nمنتظر اطلاع‌رسانی در کانال باشید.", reply_markup=keyboard)
        return SELECT_COURSE

    info = COURSE_INFO[course_id]
    context.user_data['course'] = info['name']
    context.user_data['needs_payment'] = info['needs_payment']
    context.user_data['course_id'] = course_id

    keyboard = InlineKeyboardMarkup([
        [InlineKeyboardButton("📋 سرفصل‌ها", callback_data=f"sarfasl_{course_id}")],
        [InlineKeyboardButton("✅ ثبت‌نام", callback_data=f"register_{course_id}")],
        [InlineKeyboardButton("🔙 بازگشت", callback_data=info['back'])],
    ])
    await query.message.edit_text(text=info['desc'], reply_markup=keyboard)
    return SELECT_COURSE

async def show_sarfasl(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    course_id = query.data.split("_")[1]
    info = COURSE_INFO[course_id]
    keyboard = InlineKeyboardMarkup([
        [InlineKeyboardButton("✅ ثبت‌نام", callback_data=f"register_{course_id}")],
        [InlineKeyboardButton("🔙 بازگشت", callback_data=f"course_{course_id}")],
    ])
    await query.message.edit_text(text=info['sarfasl'], reply_markup=keyboard)
    return SELECT_COURSE

async def start_register(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    course_id = query.data.split("_")[1]
    info = COURSE_INFO[course_id]
    context.user_data['course'] = info['name']
    context.user_data['needs_payment'] = info['needs_payment']
    context.user_data['course_id'] = course_id
    await query.message.reply_text("لطفا نام خود را وارد کنید:")
    return FNAME

async def fname(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data['fname'] = update.message.text
    await update.message.reply_text("لطفا نام خانوادگی خود را وارد کنید:")
    return LNAME

async def lname(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data['lname'] = update.message.text
    await update.message.reply_text("لطفا نام و نام خانوادگی خود را به انگلیسی وارد کنید:")
    return LATIN_NAME

async def latin_name(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data['latin_name'] = update.message.text
    await update.message.reply_text("کد ملی خود را جهت صدور مدرک وارد کنید:")
    return MELLI

async def melli(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data['melli'] = update.message.text
    await update.message.reply_text("لطفا تاریخ تولد خود را وارد کنید:")
    return BIRTH

async def birth(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data['birth'] = update.message.text
    await update.message.reply_text("لطفا مقطع تحصیلی خود را وارد کنید:")
    return TAHSILI

async def tahsili(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data['tahsili'] = update.message.text
    await update.message.reply_text("لطفا رشته تحصیلی و گرایش خود را وارد کنید:")
    return RESHTE

async def reshte(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data['reshte'] = update.message.text
    await update.message.reply_text("لطفا آدرس ایمیل خود را وارد کنید:")
    return EMAIL

async def email(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data['email'] = update.message.text
    await update.message.reply_text("لطفا شماره تماس خود را وارد کنید:")
    return PHONE

async def phone(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data['phone'] = update.message.text
    await update.message.reply_text("آیا مدرک دانشگاه تهران می‌خواهید؟ (بله/خیر)")
    return DANESHGAH

async def daneshgah(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data['daneshgah'] = update.message.text
    await update.message.reply_text(
        "آیا امتیاز بازآموزی می‌خواهید؟\n(مناسب دانشجویان و فارغ‌التحصیلان رشته‌های زیر نظر وزارت بهداشت)\n(بله/خیر)"
    )
    return AMTIAZ

async def amtiaz(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data['amtiaz'] = update.message.text
    context.user_data['user_id'] = update.message.from_user.id
    if context.user_data['needs_payment']:
        await update.message.reply_text(
            f"جهت ثبت‌نام مبلغ را به شماره کارت زیر واریز نمایید:\n\n"
            f"💳 {CARD_NUMBER}\n"
            f"به نام: {CARD_OWNER}\n\n"
            f"پس از واریز، تصویر فیش را ارسال کنید 🙏"
        )
        return FICHE
    else:
        await send_to_admin(update, context)
        await update.message.reply_text("✅ اطلاعات شما دریافت شد. به زودی با شما تماس گرفته می‌شود.")
        return ConversationHandler.END

async def fiche(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await send_to_admin(update, context, has_fiche=True, fiche_message=update.message)
    await update.message.reply_text("✅ فیش دریافت شد. منتظر تایید پشتیبانی باشید 🙏")
    return ConversationHandler.END

async def send_to_admin(update, context, has_fiche=False, fiche_message=None):
    d = context.user_data
    summary = (
        f"📋 ثبت‌نام جدید - Cell Saga\n\n"
        f"🎓 دوره: {d['course']}\n"
        f"👤 نام: {d['fname']} {d['lname']}\n"
        f"🔤 لاتین: {d['latin_name']}\n"
        f"🪪 کد ملی: {d['melli']}\n"
        f"📅 تولد: {d['birth']}\n"
        f"📚 مقطع: {d['tahsili']}\n"
        f"🔬 رشته: {d['reshte']}\n"
        f"📧 ایمیل: {d['email']}\n"
        f"📱 تلفن: {d['phone']}\n"
        f"🏛 مدرک تهران: {d['daneshgah']}\n"
        f"⭐ بازآموزی: {d['amtiaz']}"
    )
    keyboard = InlineKeyboardMarkup([[
        InlineKeyboardButton("✅ تایید", callback_data=f"approve_{d['user_id']}_{d['course_id']}"),
        InlineKeyboardButton("❌ رد", callback_data=f"reject_{d['user_id']}")
    ]])
    if has_fiche and fiche_message.photo:
        await context.bot.send_photo(chat_id=ADMIN_ID, photo=fiche_message.photo[-1].file_id, caption=summary, reply_markup=keyboard)
    elif has_fiche and fiche_message.document:
        await context.bot.send_document(chat_id=ADMIN_ID, document=fiche_message.document.file_id, caption=summary, reply_markup=keyboard)
    else:
        await context.bot.send_message(chat_id=ADMIN_ID, text=summary, reply_markup=keyboard)

async def handle_approval(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    parts = query.data.split("_")
    action = parts[0]
    user_id = int(parts[1])
    if action == "approve":
        course_id = parts[2]
        if course_id == "1":
            msg = f"✅ ثبت‌نام شما تایید شد!\nلینک گروه ژورنال کلاب: {JOURNAL_LINK}"
        else:
            msg = "✅ ثبت‌نام شما تایید شد! به زودی لینک یا اطلاعات بیشتر برای شما ارسال می‌شود."
        await context.bot.send_message(chat_id=user_id, text=msg)
        new_text = "✅ تایید شد"
    else:
        await context.bot.send_message(chat_id=user_id, text="❌ ثبت‌نام شما تایید نشد. برای پیگیری به پشتیبانی پیام دهید.")
        new_text = "❌ رد شد"
    try:
        if query.message.caption:
            await query.edit_message_caption(caption=query.message.caption + f"\n\n{new_text}")
        else:
            await query.edit_message_text(text=query.message.text + f"\n\n{new_text}")
    except Exception:
        pass

async def cancel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("ثبت‌نام لغو شد.")
    return ConversationHandler.END

app = ApplicationBuilder().token(TOKEN).build()

conv_handler = ConversationHandler(
    entry_points=[CommandHandler("start", start)],
    states={
        SELECT_COURSE: [
            CallbackQueryHandler(check_join, pattern="^check_join$"),
            CallbackQueryHandler(menu_kargah, pattern="^menu_kargah$"),
            CallbackQueryHandler(menu_journal, pattern="^menu_journal$"),
            CallbackQueryHandler(menu_webinar, pattern="^menu_webinar$"),
            CallbackQueryHandler(back_main, pattern="^back_main$"),
            CallbackQueryHandler(show_sarfasl, pattern="^sarfasl_"),
            CallbackQueryHandler(select_course, pattern="^course_"),
            CallbackQueryHandler(start_register, pattern="^register_"),
        ],
        FNAME: [MessageHandler(filters.TEXT & ~filters.COMMAND, fname)],
        LNAME: [MessageHandler(filters.TEXT & ~filters.COMMAND, lname)],
        LATIN_NAME: [MessageHandler(filters.TEXT & ~filters.COMMAND, latin_name)],
        MELLI: [MessageHandler(filters.TEXT & ~filters.COMMAND, melli)],
        BIRTH: [MessageHandler(filters.TEXT & ~filters.COMMAND, birth)],
        TAHSILI: [MessageHandler(filters.TEXT & ~filters.COMMAND, tahsili)],
        RESHTE: [MessageHandler(filters.TEXT & ~filters.COMMAND, reshte)],
        EMAIL: [MessageHandler(filters.TEXT & ~filters.COMMAND, email)],
        PHONE: [MessageHandler(filters.TEXT & ~filters.COMMAND, phone)],
        DANESHGAH: [MessageHandler(filters.TEXT & ~filters.COMMAND, daneshgah)],
        AMTIAZ: [MessageHandler(filters.TEXT & ~filters.COMMAND, amtiaz)],
        FICHE: [MessageHandler(filters.PHOTO | filters.Document.ALL, fiche)],
    },
    fallbacks=[CommandHandler("cancel", cancel)],
    allow_reentry=True,
)

app.add_handler(conv_handler)
app.add_handler(CallbackQueryHandler(handle_approval, pattern="^(approve|reject)_"))
app.run_polling()
