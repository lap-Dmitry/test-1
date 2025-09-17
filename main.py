import telebot
# Импортируем функции из bot_logic
from bot_logic import gen_pass, gen_emodji, flip_coin, new_calc
import requests
# from model import get_class
# Замени 'TOKEN' на токен твоего бота
bot = telebot.TeleBot("7873196642:AAHOct1Ig4Y2OL7uegxIQcySz_qjdJHZXE0")


@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(
        message, "Привет! Я твой Telegram бот. Напиши команду /hello, /bye, /pass, /emodji, /coin или /duck  ")


@bot.message_handler(commands=['hello'])
def send_hello(message):
    bot.reply_to(message, "Привет! Как дела?")


@bot.message_handler(commands=['bye'])
def send_bye(message):
    bot.reply_to(message, "Пока! Удачи!")


@bot.message_handler(commands=['pass'])
def send_password(message):
    # Устанавливаем длину пароля, например, 10 символов
    password = gen_pass(10)
    bot.reply_to(message, f"Вот твой сгенерированный пароль: {password}")

@bot.message_handler(commands=['heh'])
def send_heh(message):
    count_heh = int(message.text.split()[1]) if len(message.text.split()) > 1 else 5
    bot.reply_to(message, "he" * count_heh)

@bot.message_handler(commands=['emodji'])
def send_emodji(message):
    emodji = gen_emodji()
    bot.reply_to(message, f"Вот эмоджи': {emodji}")


@bot.message_handler(commands=['coin'])
def send_coin(message):
    coin = flip_coin()
    bot.reply_to(message, f"Монетка выпала так: {coin}")


def get_image_url():
    url = 'https://random-d.uk/api/random'
    res = requests.get(url)
    data = res.json()
    return data['url']


@bot.message_handler(commands=['duck'])
def duck(message):
    '''По команде /duck возвращает фото утки'''
    image_url = get_image_url()
    bot.send_message(message.chat.id, image_url)
    
@bot.message_handler(commands=['calc'])
def send_calc(message):
    bot.reply_to(message, "Пример: 4+4")
    bot.register_next_step_handler(message, calc)
def calc(message):
    total = message.text
    num1 = total[0]
    num2 = total[2]
    operator = total[1]
    # print(num1, num2, operator)
    print(len(total))
    print(total)
    result = new_calc(int(num1), int(num2), operator)
    bot.reply_to(message, f"Результат: {result}")
    # bot.reply_to(message, f"Вот твой сгенерированный пароль: {num1, num2, op}")
@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, message.text)
# @bot.message_handler(content_types=['photo'])
# def handle_docs_photo(message):
#     '''При отправке изображения, проводит его анализ'''
#     # Проверяем, есть ли фотографии
#     if not message.photo:
#         return bot.send_message(message.chat.id, "Вы забыли загрузить картинку :(")

#     # Получаем файл и сохраняем его
#     file_info = bot.get_file(message.photo[-1].file_id)
#     file_name = file_info.file_path.split('/')[-1]

    # Загружаем файл и сохраняем
    # downloaded_file = bot.download_file(file_info.file_path)
    # with open(file_name, 'wb') as new_file:
    #     new_file.write(downloaded_file)

    # # Анализируем изображение
    # result = get_class(model_path="./keras_model.h5", labels_path="labels.txt", image_path=file_name)
    # bot.send_messagec(message.chat.id, result)

# Запускаем бота
bot.polling()
