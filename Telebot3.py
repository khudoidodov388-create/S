from PIL import Image
import telebot
import os
from telebot.types import BotCommand

bot = telebot.TeleBot('8375448458:AAHcxy-FjyFzYutqi_rVLpT-aeePhW2t51c')

input_path = None
current_format = 'JPEG'

def commands():
    com = [
        BotCommand(command='/start', description='Барои оғоз кардани бот 🚀'),
        BotCommand(command='/help', description='Дастурҳо барои истифода'),
        BotCommand(command='/convert', description='Иваз кардани формат'),
        BotCommand(command='/resize', description='Танзим додани андоза')
    ]
    bot.set_my_commands(com)

@bot.message_handler(commands=['start'])
def start(message):
    global input_path, current_format
    input_path = None
    current_format = 'JPEG'
    bot.send_message(message.chat.id, 'Салом! Лутфан тасвирро фиристед, то коркард кунед. Барои кӯмак - /help')

@bot.message_handler(commands=['help'])
def help_command(message):
    help_text = (
        "/start - Оғоз\n"
        "/help - Дастурҳо\n"
        "/convert - Форматро иваз кунед\n"
        "/resize - Андоза тағир диҳед\n"
        "Пас аз фармони мувофиқат, тасвирро фиристед."
    )
    bot.send_message(message.chat.id, help_text)

@bot.message_handler(commands=['convert'])
def convert_command(message):
    bot.send_message(message.chat.id, 'Мехоҳед кадом формат? (JPEG, PNG, BMP, GIF)')
    bot.register_next_step_handler(message, set_format)

def set_format(message):
    global current_format
    format_input = message.text.strip().upper()
    if format_input in ['JPEG', 'PNG', 'BMP', 'GIF']:
        current_format = format_input
        bot.send_message(message.chat.id, f'Формат ба {current_format} иваз шуд. Акнун тасвирро фиристед.')
    else:
        bot.send_message(message.chat.id, 'Формат нодуруст. Лутфан, JPEG, PNG, BMP ё GIF нависед.')
        bot.register_next_step_handler(message, set_format)

@bot.message_handler(commands=['resize'])
def resize_command(message):
    bot.send_message(message.chat.id, 'Лутфан андозаҳоро нависед (масалан: 800х600).')
    bot.register_next_step_handler(message, handle_resize)

def handle_resize(message):
    global input_path
    size_input = message.text.strip().lower()
    if 'x' not in size_input:
        bot.send_message(message.chat.id, 'Формат нодуруст. Лутфан, масалан: 800x600.')
        bot.register_next_step_handler(message, handle_resize)
        return
    try:
        width_str, height_str = size_input.split('x')
        width = int(width_str.strip())
        height = int(height_str.strip())
        if input_path:
            with Image.open(input_path) as img:
                resized_img = img.resize((width, height))
                save_path = f'resized_{message.message_id}.{current_format.lower()}'
                resized_img.save(save_path, format=current_format)
                with open(save_path, 'rb') as photo:
                    bot.send_photo(message.chat.id, photo)
                os.remove(input_path)
                os.remove(save_path)
        else:
            bot.send_message(message.chat.id, 'Лутфан аввал тасвирро фиристед.')
    except Exception as e:
        bot.send_message(message.chat.id, f'Хатогӣ: {e}')

@bot.message_handler(content_types=['photo', 'document'])
def handle_image(message):
    global input_path
    try:
        if message.content_type == 'photo':
            file_info = bot.get_file(message.photo[-1].file_id)
        elif message.content_type == 'document':
            if message.document.mime_type.startswith('image/'):
                file_info = bot.get_file(message.document.file_id)
            else:
                bot.send_message(message.chat.id, 'Лутфан, танҳо тасвирҳоро фиристед.')
                return
        else:
            bot.send_message(message.chat.id, 'Лутфан, танҳо тасвирҳоро фиристед.')
            return
        downloaded_file = bot.download_file(file_info.file_path)
        input_path = f'temp_{message.message_id}.jpg'
        with open(input_path, 'wb') as new_file:
            new_file.write(downloaded_file)
        bot.send_message(message.chat.id, 'Тасвир қабул шуд. Ҳоло метавонед формати онро иваз кунед (/convert) ё андоза тағир диҳед (/resize).')
    except Exception as e:
        bot.send_message(message.chat.id, f'Хатогӣ: {e}')

commands()
bot.polling()