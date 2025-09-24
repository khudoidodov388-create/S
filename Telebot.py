import telebot
from telebot import types
from telebot.types import BotCommand

user_dictionary = {}
bot = telebot.TeleBot('8361732658:AAGSA3OF2oMGwl8I_dZyFmI_Jx-qDfFJNyw')

def commands():
    com = [
        BotCommand(command='/start', description='For starting bot 🚀')
    ]
    bot.set_my_commands(com)

@bot.message_handler(commands=['start'])
def start(message):
    name = message.from_user.first_name

    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = types.KeyboardButton('Add ➕')
    btn2 = types.KeyboardButton('View 👀')
    btn3 = types.KeyboardButton('Update 📝')
    btn4 = types.KeyboardButton('Delete ❌')
    btn5 = types.KeyboardButton('Clear 🗑')
    markup.add(btn1, btn2, btn3, btn4, btn5)

    bot.send_message(message.chat.id, f'Салом {name} 👋 | Select your option!', reply_markup=markup)

def add_info(id, info):
    if id in user_dictionary:
        user_dictionary[id].append(info)
    else:
        user_dictionary[id] = [info]

def view_info(id):
    if id not in user_dictionary:
        bot.send_message(id, 'Info is not found!')
    else:
        val = user_dictionary[id]
        for i in val:
            bot.send_message(id, f'Key --> {id} | values --> {i}')

def delete(id, index):
    if id not in user_dictionary:
        bot.send_message(id, 'User not found!')
        return

    if not (0 <= index < len(user_dictionary[id])):
        bot.send_message(id, 'Invalid index!')
        return
    else:
        deleted_info = user_dictionary[id].pop(index)
        bot.send_message(id, f'Deleted info: {deleted_info}')

def update(id, index, new_info):
    if id not in user_dictionary:
        bot.send_message(id, 'User not found!')
        return

    if not (0 <= index < len(user_dictionary[id])):
        bot.send_message(id, 'Invalid index!')
        return
    else:
        user_dictionary[id][index] = new_info
        bot.send_message(id, f'Info at index [index] updated to: {new_info}')

def clear(id):
    if id not in user_dictionary or not user_dictionary[id]:
        bot.send_message(id, 'No info to clear!')
        return
    user_dictionary[id] = []
    bot.send_message(id, 'All info cleared successfully.')

def process_info_add(message):
    id = message.chat.id
    info = message.text
    add_info(id, info)

def process_info_update(message):
    id = message.chat.id
    info = message.text.strip()
    try:
        parts = info.split(' ', 1)
        ind = int(parts[0])
        new_info = parts[1]
        update(id, ind, new_info)
    except (IndexError, ValueError):
        bot.send_message(id, 'Invalid format! Use: <index> <new info>')

def process_info_delet(message):
    id = message.chat.id
    info = message.text.strip()
    try:
        ind = int(info)
        delete(id, ind)
    except ValueError:
        bot.send_message(id, 'Invalid format! Enter index as a number.')

@bot.message_handler(func=lambda message: True)
def hendler_button(message):
    sms = message.text
    id = message.chat.id

    if sms == 'Add ➕':
        bot.send_message(id, 'Please Enter your info')
        bot.register_next_step_handler(message, process_info_add)
    elif sms == 'View 👀':
        view_info(id)
    elif sms == 'Update 📝':
        bot.send_message(id, 'Please Enter index and new info format example ~index(1) New info~')
        bot.register_next_step_handler(message, process_info_update)
    elif sms == 'Delete ❌':
        bot.send_message(id, 'Please Enter index for delet info format example ~index(1)~')
        bot.register_next_step_handler(message, process_info_delet)
    elif sms == 'Clear 🗑':
        clear(id)
    else:
        bot.send_message(id, 'invalid request')

def aaa():
    import time
    print('-'*112)

    for k,v in user_dictionary.items():
        print(f'| Key --> {k:<12} | Values --> {str(v):<100} |')
    time.sleep(5)

aaa()
commands()
bot.polling()
