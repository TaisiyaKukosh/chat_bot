import datetime

def handle_greeting(bot, match):
    if bot.name:
        return f"Здравствуйте, {bot.name}!"
    return "Здравствуйте! Чем могу помочь?"

def handle_farewell(bot, match):
    return "До свидания!"

def handle_set_name(bot, match):
    name = match.group(1).strip()
    bot.name = name
    return f"Приятно познакомиться, {name}!"

def handle_weather(bot, match):
    city = match.group(1).strip()
    return f"Погода в городе {city} (демо-режим): солнечно"

def handle_how_are_you(bot, match):
    return "У меня всё отлично, спасибо! А у вас?"

def handle_time(bot, match):
    now = datetime.datetime.now().strftime("%H:%M")
    return f"Сейчас {now}."

def handle_addition(bot, match):
    a = float(match.group(1))
    b = float(match.group(2))
    return f"Результат: {a} + {b} = {a + b}"