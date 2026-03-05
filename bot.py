import telebot
import os
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

BOT_TOKEN = os.environ.get("BOT_TOKEN", "8673725100:AAGLTlgY034oQxyj7Bk33k95q4rn9jKbAEE")
ADMIN_ID = int(os.environ.get("ADMIN_ID", "1023179727"))

bot = telebot.TeleBot(BOT_TOKEN)

# Хранилище ответов
user_data = {}

QUESTIONS = [
    {
        "id": "q1",
        "text": "👋 Привет! Это анкета для отбора личного ассистента Никиты.\n\nЗаймёт ~15 минут. Отвечай честно — нет правильных и неправильных ответов.\n\n*Вопрос 1/18*\nТвой возраст и город проживания? Кратко опиши себя в 2–3 предложениях.",
        "type": "text"
    },
    {
        "id": "q2",
        "text": "*Вопрос 2/18*\nЧем занимался(ась) последние 1–2 года? Что умеешь, что любишь делать?",
        "type": "text"
    },
    {
        "id": "q3",
        "text": "*Вопрос 3/18*\nЕсть ли у тебя сейчас другая работа или обязательства, которые могут мешать быть на связи с 8:00 до 20:00?",
        "type": "choice",
        "options": [
            ("✅ Нет, я полностью свободен(на)", "no", 10),
            ("⚡ Есть частичная занятость, готов(а) совмещать", "partial", 7),
            ("⚠️ Да, есть обязательства — нужно обсуждать", "yes", 4),
        ]
    },
    {
        "id": "q4",
        "text": "*Вопрос 4/18*\nТебе дают задачу без чёткой инструкции. Твоя первая реакция?",
        "type": "choice",
        "options": [
            ("🔍 Сразу уточняю все детали, без понимания не начинаю", "a", 6),
            ("⚙️ Разбираюсь сам(а), потом уточняю если застрял(а)", "b", 9),
            ("📋 Декомпозирую задачу, делаю план, потом уточняю", "c", 10),
            ("😰 Чувствую тревогу — мне нужна чёткая постановка", "d", 2),
        ]
    },
    {
        "id": "q5",
        "text": "*Вопрос 5/18*\nТебя просят выполнить 10 мелких задач сегодня. Что происходит к вечеру?",
        "type": "choice",
        "options": [
            ("🔥 Все 10 закрыты, список вычеркнут — это кайф", "a", 10),
            ("✅ 7–8 сделано, остальное перенесено с пометкой", "b", 8),
            ("📌 Сделал(а) важные, мелочь откладываю", "c", 5),
            ("😓 Устал(а), потерял(а) фокус — продуктивность упала", "d", 2),
        ]
    },
    {
        "id": "q6",
        "text": "*Вопрос 6/18*\nКак ты реагируешь, когда руководитель меняет задачу на полпути?",
        "type": "choice",
        "options": [
            ("🔄 Перестраиваюсь быстро — гибкость моя сильная сторона", "a", 10),
            ("❓ Уточняю причину изменения, потом перестраиваюсь", "b", 9),
            ("😤 Немного раздражаюсь, но делаю", "c", 6),
            ("😟 Это меня выбивает — люблю доводить начатое до конца", "d", 7),
        ]
    },
    {
        "id": "q7",
        "text": "*Вопрос 7/18*\nКак ты работаешь с информацией? Где фиксируешь задачи и заметки?",
        "type": "choice",
        "options": [
            ("📱 Таск-менеджер: Notion, Todoist, TickTick и т.д.", "a", 10),
            ("📝 Заметки в телефоне / Google Keep", "b", 8),
            ("📓 Блокнот / бумага", "c", 6),
            ("🧠 В голове — обычно всё помню", "d", 3),
        ]
    },
    {
        "id": "q8",
        "text": "*Вопрос 8/18*\nТебе надо найти поставщика для бизнеса лучше, чем текущий. Что ты сделаешь первым делом?\n\n_Опиши свой алгоритм действий_",
        "type": "text"
    },
    {
        "id": "q9",
        "text": '*Вопрос 9/18*\nНикита говорит: «Хочу прямо сейчас потратить 500 000₽ на рекламу — чувствую, что пора». Твоя реакция?',
        "type": "choice",
        "options": [
            ("🚀 Сразу ищу подрядчиков — решение за руководителем", "a", 4),
            ("📊 Прошу 1 день: анализирую цифры и готовлю резюме рисков", "b", 10),
            ("💬 Прямо говорю: давай сначала посмотрим на цифры", "c", 9),
            ("🤐 Молчу — это не моё дело останавливать руководителя", "d", 1),
        ]
    },
    {
        "id": "q10",
        "text": "*Вопрос 10/18*\nВ 19:50 прилетает срочная задача. Твоя реакция?",
        "type": "choice",
        "options": [
            ("⚡ Делаю — срочное значит срочное", "a", 10),
            ("🕐 Уточняю дедлайн — если можно утром, перенесу", "b", 9),
            ("🤔 Зависит от задачи: простое сделаю, сложное обсудим", "c", 9),
            ("📅 Рабочий день до 20:00 — это крайний случай", "d", 7),
        ]
    },
    {
        "id": "q11",
        "text": "*Вопрос 11/18*\nОцени свой уровень работы с Google Таблицами (формулы, сводные, фильтры)\n\n1 — совсем не умею, 5 — продвинутый уровень",
        "type": "scale"
    },
    {
        "id": "q12",
        "text": "*Вопрос 12/18*\nКакие инструменты AI уже используешь в работе или жизни?\n\n_ChatGPT, Claude, Midjourney, другое... или напиши что не используешь_",
        "type": "text"
    },
    {
        "id": "q13",
        "text": "*Вопрос 13/18*\nУмеешь ли ты водить машину? Есть ли водительское удостоверение?",
        "type": "choice",
        "options": [
            ("🚗 Да, есть права и машина", "yes_car", 10),
            ("📄 Есть права, машины нет", "yes_nocar", 7),
            ("❌ Нет прав", "no", 4),
        ]
    },
    {
        "id": "q14",
        "text": "*Вопрос 14/18*\nЗачем тебе эта работа? Что ты хочешь получить через год работы с Никитой?\n\n_Честно, без шаблонов_",
        "type": "text"
    },
    {
        "id": "q15",
        "text": "*Вопрос 15/18*\nЧто для тебя важнее на старте?",
        "type": "choice",
        "options": [
            ("💰 Деньги — хочу максимальную ставку с первого месяца", "money", 5),
            ("📈 Рост и возможности — готов(а) доказывать ценность", "growth", 10),
            ("⚖️ Важно и то, и другое — ищу баланс", "both", 8),
            ("🔒 Стабильность — хочу понимать что ждёт через 6 месяцев", "stability", 4),
        ]
    },
    {
        "id": "q16",
        "text": "*Вопрос 16/18*\nБыла ли ситуация, когда ты взял(а) на себя больше, чем мог(ла) потянуть? Что произошло?\n\n_Кратко: ситуация → что сделал(а) → чем закончилось_",
        "type": "text"
    },
    {
        "id": "q17",
        "text": "*Вопрос 17/18*\nЕсть ли у тебя вопросы или опасения по этой вакансии?\n\n_Любые — лучше задать сейчас, чем молчать_",
        "type": "text"
    },
    {
        "id": "q18",
        "text": "*Вопрос 18/18*\nОдна фраза: почему именно ты?\n\n_Без воды — одно честное предложение_",
        "type": "text"
    },
]

SCORE_MAP = {
    "q3":  {"no": 10, "partial": 7, "yes": 4},
    "q4":  {"a": 6, "b": 9, "c": 10, "d": 2},
    "q5":  {"a": 10, "b": 8, "c": 5, "d": 2},
    "q6":  {"a": 10, "b": 9, "c": 6, "d": 7},
    "q7":  {"a": 10, "b": 8, "c": 6, "d": 3},
    "q9":  {"a": 4, "b": 10, "c": 9, "d": 1},
    "q10": {"a": 10, "b": 9, "c": 9, "d": 7},
    "q13": {"yes_car": 10, "yes_nocar": 7, "no": 4},
    "q15": {"money": 5, "growth": 10, "both": 8, "stability": 4},
}


def get_question_index(user_id):
    return user_data.get(user_id, {}).get("current", 0)


def init_user(user_id, username, full_name):
    user_data[user_id] = {
        "current": 0,
        "answers": {},
        "score": 0,
        "username": username,
        "full_name": full_name,
    }


def build_choice_keyboard(options, q_id):
    markup = InlineKeyboardMarkup()
    for label, value, _ in options:
        markup.add(InlineKeyboardButton(label, callback_data=f"{q_id}|{value}"))
    return markup


def build_scale_keyboard(q_id):
    markup = InlineKeyboardMarkup(row_width=5)
    buttons = [InlineKeyboardButton(str(i), callback_data=f"{q_id}|{i}") for i in range(1, 6)]
    markup.add(*buttons)
    return markup


def send_question(chat_id, index):
    if index >= len(QUESTIONS):
        finish_quiz(chat_id)
        return
    q = QUESTIONS[index]
    if q["type"] == "text":
        bot.send_message(chat_id, q["text"], parse_mode="Markdown")
    elif q["type"] == "choice":
        markup = build_choice_keyboard(q["options"], q["id"])
        bot.send_message(chat_id, q["text"], parse_mode="Markdown", reply_markup=markup)
    elif q["type"] == "scale":
        markup = build_scale_keyboard(q["id"])
        bot.send_message(chat_id, q["text"], parse_mode="Markdown", reply_markup=markup)


def calc_score(user_id):
    answers = user_data[user_id]["answers"]
    total = 0
    for q_id, value in answers.items():
        if q_id in SCORE_MAP and isinstance(value, str):
            total += SCORE_MAP[q_id].get(value, 5)
        elif q_id == "q11" and isinstance(value, int):
            total += value * 2
        elif isinstance(value, str) and len(value) > 100:
            total += 3
        elif isinstance(value, str) and len(value) > 40:
            total += 2
        elif isinstance(value, str) and len(value) > 10:
            total += 1
    return min(100, total)


def finish_quiz(chat_id):
    uid = chat_id
    score = calc_score(uid)
    user_data[uid]["score"] = score

    if score >= 75:
        result_emoji = "🔥"
        result_title = "Сильный кандидат"
        result_msg = "Анкета показывает высокое совпадение с профилем. Никита скорее всего захочет познакомиться лично!"
    elif score >= 50:
        result_emoji = "👀"
        result_title = "Есть потенциал"
        result_msg = "Есть интересные стороны, но и вопросы. Стоит поговорить вживую чтобы разобраться в деталях."
    else:
        result_emoji = "🤔"
        result_title = "Пока не совпадение"
        result_msg = "Анкета показывает, что ожидания и стиль работы могут не совпасть. Это не плохо — просто другой путь."

    # Сообщение кандидату
    bot.send_message(
        chat_id,
        f"{result_emoji} *Анкета завершена!*\n\n"
        f"Твой результат: *{score}/100*\n"
        f"*{result_title}*\n\n"
        f"{result_msg}\n\n"
        f"_Никита получил твои ответы и свяжется если увидит совпадение. Удачи! 🚀_",
        parse_mode="Markdown"
    )

    # Отправка результатов Никите
    answers = user_data[uid]["answers"]
    uname = user_data[uid].get("username", "нет username")
    fname = user_data[uid].get("full_name", "Неизвестно")

    def escape(text):
        """Убираем спецсимволы чтобы не ломать Markdown"""
        if not isinstance(text, str):
            text = str(text)
        for ch in ['_', '*', '`', '[', ']']:
            text = text.replace(ch, '\\' + ch)
        return text

    summary = (
        f"{'='*40}\n"
        f"📋 НОВАЯ АНКЕТА\n"
        f"{'='*40}\n"
        f"👤 Кандидат: {fname}\n"
        f"🔗 Username: @{uname}\n"
        f"🆔 ID: {uid}\n"
        f"⭐ Результат: {score}/100 — {result_title} {result_emoji}\n"
        f"{'='*40}\n\n"
    )

    q_labels = {
        "q1": "О себе", "q2": "Опыт и навыки", "q3": "Занятость",
        "q4": "Реакция на задачу", "q5": "10 задач за день", "q6": "Смена задачи",
        "q7": "Фиксация задач", "q8": "Поиск поставщика", "q9": "Импульсная трата",
        "q10": "Задача в 19:50", "q11": "Google Таблицы (1-5)", "q12": "AI инструменты",
        "q13": "Права", "q14": "Мотивация", "q15": "Приоритет на старте",
        "q16": "Взял больше чем мог", "q17": "Вопросы по вакансии", "q18": "Почему именно ты"
    }

    for i, q in enumerate(QUESTIONS, 1):
        qid = q["id"]
        answer = answers.get(qid, "—")
        label = q_labels.get(qid, qid)
        summary += f"{i}. {label}:\n{answer}\n\n"

    # Разбиваем на части если длинное
    max_len = 4000
    parts = [summary[i:i+max_len] for i in range(0, len(summary), max_len)]
    for part in parts:
        bot.send_message(ADMIN_ID, part)


@bot.message_handler(commands=["start"])
def start(message):
    uid = message.from_user.id
    username = message.from_user.username or "нет"
    full_name = message.from_user.full_name or "Неизвестно"
    init_user(uid, username, full_name)

    bot.send_message(
        uid,
        "👋 *Привет!*\n\n"
        "Это анкета для отбора *личного ассистента Никиты* — предпринимателя с 15-летним опытом и мебельным производством на 6000 единиц в месяц.\n\n"
        "📝 *18 вопросов*, ~15 минут\n"
        "✅ Нет правильных и неправильных ответов — только честные\n"
        "🚀 Лучшие кандидаты получат приглашение на личное собеседование\n\n"
        "Готов(а)? Поехали! 👇",
        parse_mode="Markdown"
    )
    import time
    time.sleep(1)
    send_question(uid, 0)


@bot.message_handler(func=lambda m: True)
def handle_text(message):
    uid = message.from_user.id
    if uid not in user_data:
        bot.send_message(uid, "Напиши /start чтобы начать анкету 👋")
        return

    idx = get_question_index(uid)
    if idx >= len(QUESTIONS):
        return

    q = QUESTIONS[idx]
    if q["type"] != "text":
        bot.send_message(uid, "👆 Пожалуйста, выбери вариант из кнопок выше")
        return

    user_data[uid]["answers"][q["id"]] = message.text
    user_data[uid]["current"] += 1
    send_question(uid, user_data[uid]["current"])


@bot.callback_query_handler(func=lambda call: True)
def handle_callback(call):
    uid = call.from_user.id
    if uid not in user_data:
        bot.answer_callback_query(call.id)
        return

    idx = get_question_index(uid)
    if idx >= len(QUESTIONS):
        bot.answer_callback_query(call.id)
        return

    q = QUESTIONS[idx]
    parts = call.data.split("|")
    if len(parts) != 2:
        bot.answer_callback_query(call.id)
        return

    q_id, value = parts
    if q_id != q["id"]:
        bot.answer_callback_query(call.id, "Это уже пройденный вопрос")
        return

    # Сохраняем ответ
    if q["type"] == "scale":
        user_data[uid]["answers"][q_id] = int(value)
    else:
        user_data[uid]["answers"][q_id] = value
        # Найти текст выбранного варианта
        for label, val, score in q.get("options", []):
            if val == value:
                user_data[uid]["answers"][q_id + "_label"] = label
                break

    user_data[uid]["current"] += 1
    bot.answer_callback_query(call.id, "✅ Записано!")

    try:
        bot.edit_message_reply_markup(call.message.chat.id, call.message.message_id, reply_markup=None)
    except:
        pass

    send_question(uid, user_data[uid]["current"])


print("🤖 Бот запущен...")
bot.infinity_polling()
