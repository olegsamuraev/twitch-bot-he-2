
import irc.client
import time

NICKNAME = "AOMAKYU"
TOKEN = "oauth:gyqwfwysju140z276s1outxy4wxcxw"
CHANNEL = "o_LILIT_o"

COMMANDS = {
    "!тг": "Мой тг - https://t.me/lilit_gta5rp",
    "!ютуб": "Мой ютуб - https://www.youtube.com/@LILIT2000",
    "!донат": "Донатик - Поддержка стримера - https://www.donationalerts.com/r/o_lilit_o https://new.donatepay.ru/@LILIT",
    "!редукс": "Все моды из моей сборки есть только в Network Graphics - https://ntw.graphics/?utm_source=youtube&utm_medium=social&utm_campaign=lilit",
}

# Розыгрыш
giveaway_active = False
participants = set()
giveaway_word = None

def on_connect(connection, event):
    connection.join(CHANNEL)
    print(f"✅ Подключено к {CHANNEL}!")

def on_pubmsg(connection, event):
    global giveaway_active, participants, giveaway_word
    username = event.source.nick.lower()
    message = event.arguments[0].strip()

    # --- Базовые команды ---
    if message in COMMANDS:
        connection.privmsg(CHANNEL, COMMANDS[message])
        return

    # --- Запуск розыгрыша с кодовым словом ---
    if message.lower().startswith("!giveaway "):
        if giveaway_active:
            connection.privmsg(CHANNEL, "❗ Розыгрыш уже идёт!")
            return
        parts = message.split(" ", 1)
        if len(parts) < 2:
            connection.privmsg(CHANNEL, "❌ Укажи кодовое слово! Пример: !giveaway котик")
            return
        giveaway_word = parts[1].strip().lower()
        giveaway_active = True
        participants.clear()
        connection.privmsg(CHANNEL, f"🎉 РОЗЫГРЫШ НАЧАЛСЯ! ВСЕ ПИШЕМ '{giveaway_word}' В ЧАТ!")
        return

    # --- Участие в розыгрыше ---
    if giveaway_active and message.strip().lower() == giveaway_word:
        if username not in participants:
            participants.add(username)
            print(f"Добавлен участник: {username}")

    # --- Выбор победителя ---
    if message.strip().lower() == "!roll":
        if not giveaway_active:
            connection.privmsg(CHANNEL, "❌ Сейчас розыгрыш не запущен.")
            return
        if not participants:
            connection.privmsg(CHANNEL, "❌ Нет участников в розыгрыше.")
            return
        winner = random.choice(list(participants))
        connection.privmsg(CHANNEL, f"🥳 А вот и наш счастливчик! @{winner}, у тебя 30 секунд!")
        return

    # --- Остановка розыгрыша ---
    if message.strip().lower() == "!stopgiveaway":
        if not giveaway_active:
            connection.privmsg(CHANNEL, "❌ Розыгрыш не был запущен.")
            return
        giveaway_active = False
        participants.clear()
        giveaway_word = None
        connection.privmsg(CHANNEL, "✅ Розыгрыш завершён! Спасибо за участие 🙌")
        return

REWARDS_MANAGER = "olegsamuraev"
channel_rewards = {}

def on_connect(connection, event):
    connection.join(CHANNEL)
    print(f"✅ Подключено к {CHANNEL}!")

def on_pubmsg(connection, event):
    username = event.source.nick.lower()
    message = event.arguments[0].strip()

    # Отвечаем на базовые команды
    if message in COMMANDS:
        connection.privmsg(CHANNEL, COMMANDS[message])
        return

    # Команда !hug @user только для olegsamuraev
    if message.startswith("!hug"):
        parts = message.split()
        if len(parts) < 2:
            connection.privmsg(CHANNEL, f"{username}, укажи, кого хочешь обнять! Используй: !hug @никнейм")
            return
        target = parts[1]
        if target.startswith("@"):
            target = target[1:]
        connection.privmsg(CHANNEL, f"{username} крепко крепко обнимает {target}! 🐻🌷")
        return

def main():
    reactor = irc.client.Reactor()
    try:
        c = reactor.server().connect("irc.chat.twitch.tv", 6667, NICKNAME, password=TOKEN)
    except irc.client.ServerConnectionError:
        print("Не удалось подключиться к серверу")
        return

    c.add_global_handler("welcome", on_connect)
    c.add_global_handler("pubmsg", on_pubmsg)
    reactor.process_forever()

if __name__ == "__main__":
    main()
