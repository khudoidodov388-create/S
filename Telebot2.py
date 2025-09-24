import telebot
import random
from telebot.types import BotCommand


current_question = {}
bot = telebot.TeleBot('8071001290:AAFzOQDupLuX0Gu7jNf9bxGCadC-2UDnafU')


def commands():
    com = [
        BotCommand(command='/start', description='For starting bot 🚀')
    ]
    bot.set_my_commands(com)


@bot.message_handler(commands=['start'])
def handle_start(message):
    bot.send_message(message.chat.id, "Привет! Используйте /matem для начала математической задачи.")

@bot.message_handler(commands=['matem'])
def question_handler(message):
    num1 = random.randint(1, 100)
    num2 = random.randint(1, 100)
    symb = random.choice(['+', '-', '*', '//', '%'])

    if symb in ['//', '-'] and num2 == 0:
        num2 = random.randint(1, 100)

    expression = f"{num1} {symb} {num2}"
    try:
        answer = eval(expression)
    except:
        answer = None

    current_question['answer'] = answer
    current_question['expression'] = expression

    bot.send_message(message.chat.id, f"Решите: {expression} = ?")

@bot.message_handler(func=lambda m: True)
def handle_message(message):
    if 'answer' in current_question:
        try:
            user_response = int(message.text.strip())
            correct_answer = current_question['answer']
            if user_response == correct_answer:
                bot.send_message(message.chat.id, "Правильно! Молодец.")
            else:
                bot.send_message(message.chat.id, f"Неправильно. Правильный ответ: {correct_answer}")
        except:
            bot.send_message(message.chat.id, "Пожалуйста, введите число.")
        question_handler(message)
    else:
        bot.send_message(message.chat.id, "Используйте /matem для начала задачи.")

commands()
bot.polling()