import matplotlib
from config import TOKEN
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import telebot
import io
from telebot.types import BotCommand
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton
import numpy as np

bot = telebot.TeleBot(TOKEN)
#Branch test
user_context = {}
#Commands
commands = [
    BotCommand(command="/start", description="Начало")
]
bot.set_my_commands(commands)

@bot.message_handler(commands=['start'])
def start(message):
    keyboard = InlineKeyboardMarkup()
    buttons = [
        InlineKeyboardButton(text="y = x", callback_data="button_1"),
        InlineKeyboardButton(text="y = x²", callback_data="button_2"),
        InlineKeyboardButton(text="y = x³", callback_data="button_3"),
        InlineKeyboardButton(text="y = sin(x)", callback_data="button_4"),
        InlineKeyboardButton(text="y = cos(x)", callback_data="button_5"),
        InlineKeyboardButton(text="y = tg(x)", callback_data="button_6"),
        InlineKeyboardButton(text="y = log(x)", callback_data="button_7"),
        InlineKeyboardButton(text="y = log2(x)", callback_data="button_8"),
        InlineKeyboardButton(text="Круговая диаграмма", callback_data="pie"),
        InlineKeyboardButton(text="Диаграмма рассеивания", callback_data="scatter"),
        InlineKeyboardButton(text="Столбчатая диаграмма", callback_data="bar")
    ]

    for button in buttons:
        keyboard.add(button)

    bot.send_message(message.chat.id, "Выберите опцию:", reply_markup=keyboard)


@bot.callback_query_handler(func=lambda call: True)
def callback_query(call):
    chat_id = call.message.chat.id
    user_context[chat_id] = call.data
    if call.data == "button_1":
        bot.send_message(call.message.chat.id, "Введите диапазон для графика y=x через пробел")

    elif call.data == "button_2":
        bot.send_message(call.message.chat.id, "Введите диапазон для графика y = x²")

    elif call.data == "button_3":
        bot.send_message(call.message.chat.id, "Введите диапазон для графика y = x³")

    elif call.data == "button_4":
        bot.send_message(call.message.chat.id, "Введите диапазон для графика y = sin(x)")

    elif call.data == "button_5":
        bot.send_message(call.message.chat.id, "Введите диапазон для графика y = cos(x)")

    elif call.data == "button_6":
        bot.send_message(call.message.chat.id, "Введите диапазон для графика y = tg(x)")

    elif call.data == "button_7":
        bot.send_message(call.message.chat.id, "Введите диапазон для графика y = log(x)")

    elif call.data == "button_8":
        bot.send_message(call.message.chat.id, "Введите диапазон для графика y = log2(x)")

    elif call.data == "pie":
        bot.send_message(call.message.chat.id, "Введите название для круговой диаграммы")

    elif call.data == "scatter":
        bot.send_message(call.message.chat.id, "Введите название для диаграммы рассеивания")

    elif call.data == "bar":
        bot.send_message(call.message.chat.id, "Введите название для столбчатой диаграммы")

@bot.message_handler(func=lambda message: message.text)
def handle_choice(message):
    user_topic = user_context.get(message.chat.id)
    if user_topic == "button_1":
        funct_1(message)

    elif user_topic == "button_2":
        funct_2(message)

    elif user_topic == "button_3":
        funct_3(message)

    elif user_topic == "button_4":
        funct_4(message)

    elif user_topic == "button_5":
        funct_5(message)

    elif user_topic == "button_6":
        funct_6(message)

    elif user_topic == "button_7":
        funct_7(message)

    elif user_topic == "button_8":
        funct_8(message)

    elif user_topic == "pie":
        pie(message)

    elif user_topic == "scatter":
        scatter(message)

    elif user_topic == "bar":
        bar(message)


#Функции:

#Функция для отправки созданного по x, y графика
def plot_and_send(chat_id, x, y, title):
    plt.figure()
    plt.plot(x, y)
    plt.title(title)
    plt.xlabel("x")
    plt.ylabel("y")
    plt.grid(True)

    # Сохраняем график в буфер памяти
    buf = io.BytesIO()
    plt.savefig(buf, format='png')
    buf.seek(0)
    plt.close()

    # Отправляем график пользователю
    bot.send_photo(chat_id, photo=buf)

#Функция для отправки созданного графика вида y = x
def funct_1(message):
    try:
        x_min, x_max = map(float, message.text.split())
        x = np.linspace(x_min, x_max, 100)
        y = x
        plot_and_send(message.chat.id, x, y, "Линейная функция y = x")
    except ValueError:
        bot.reply_to(message, "Введите два числа через пробел, например -10 15")

#Функция для отправки созданного графика вида y = x^2
def funct_2(message):
    try:
        x_min, x_max = map(float, message.text.split())
        x = np.linspace(x_min, x_max, 100)
        y = x ** 2
        plot_and_send(message.chat.id, x, y, "Функция y = x²")
    except ValueError:
        bot.reply_to(message, "Введите два числа через пробел, например -10 15")

#Функция для отправки созданного графика вида y = x^3
def funct_3(message):
    try:
        x_min, x_max = map(float, message.text.split())
        x = np.linspace(x_min, x_max, 100)
        y = x ** 3
        plot_and_send(message.chat.id, x, y, "Функция y = x³")
    except ValueError:
        bot.reply_to(message, "Введите два числа через пробел, например -10 15")

#Функция для отправки созданного графика вида y = sin(x)
def funct_4(message):
    try:
        x_min, x_max = map(float, message.text.split())
        x = np.linspace(x_min, x_max, 100)
        y = np.sin(x)
        plot_and_send(message.chat.id, x, y, "Функция y = sin(x)")
    except ValueError:
        bot.reply_to(message, "Введите два числа через пробел, например -10 15")

#Функция для отправки созданного графика вида y = cos(x)
def funct_5(message):
    try:
        x_min, x_max = map(float, message.text.split())
        x = np.linspace(x_min, x_max, 100)
        y = np.cos(x)
        plot_and_send(message.chat.id, x, y, "Функция y = cos(x)")
    except ValueError:
        bot.reply_to(message, "Введите два числа через пробел, например -10 15")

#Функция для отправки созданного графика вида y = tg(x)
def funct_6(message):
    try:
        x_min, x_max = map(float, message.text.split())
        x = np.linspace(x_min, x_max, 100)
        y = np.tan(x)
        plot_and_send(message.chat.id, x, y, "Функция y = tg(x)")
    except ValueError:
        bot.reply_to(message, "Введите два числа через пробел, например -10 15")

#Функция для отправки созданного графика вида y = log(x)
def funct_7(message):
    try:
        x_min, x_max = map(float, message.text.split())
        x = np.linspace(x_min, x_max, 100)
        y = np.log(x)
        plot_and_send(message.chat.id, x, y, "Функция y = log(x)")
    except ValueError:
        bot.reply_to(message, "Введите два числа через пробел, например -10 15")

#Функция для отправки созданного графика вида y = log2(x)
def funct_8(message):
    try:
        x_min, x_max = map(float, message.text.split())
        x = np.linspace(x_min, x_max, 100)
        y = np.log2(x)
        plot_and_send(message.chat.id, x, y, "Функция y = log2(x)")
    except ValueError:
        bot.reply_to(message, "Введите два числа через пробел, например -10 15")

#Функция для создания круговой диаграммы
def pie(message):
    title = message.text
    chat_id = message.chat.id
    bot.send_message(chat_id, 'Пожалуйста, введите числовые значения через пробел:')
    @bot.message_handler(func=lambda message_2: True)

    def input_values(message_2):
        global xvals_pie
        try:
            vals_text = message_2.text.split()
            xvals_pie = [int(i) for i in vals_text]
            bot.send_message(chat_id, 'Пожалуйста, введите заголовки для каждого значения через пробел:')
            bot.register_next_step_handler(message_2, input_names)

        except ValueError:
            bot.send_message(chat_id, 'Введены некорректные числовые значения. Повторите ввод.')
            bot.register_next_step_handler(message_2, input_values)

    bot.register_next_step_handler(message, input_values)

    def input_names(message_3):
        global ynames_pie
        ynames_pie = message_3.text.split()

        if len(xvals_pie) == len(ynames_pie):
            try:
                plt.figure()
                plt.title(title)
                plt.pie(xvals_pie, labels=ynames_pie, autopct='%1.1f%%')

                buf = io.BytesIO()
                plt.savefig(buf, format='png')
                buf.seek(0)
                plt.close()

                bot.send_photo(chat_id, photo=buf)

            except Exception as e:
                bot.send_message(chat_id, f"Произошла ошибка при создании диаграммы: {e}")
                return
        else:
            bot.send_message(chat_id,'Количество значений и заголовков не совпадает!')
            return

#Функция для создания рассеянной диаграммы
def scatter(message):
    title = message.text
    chat_id = message.chat.id
    bot.send_message(chat_id, 'Пожалуйста, введите подпись для оси x')
    @bot.message_handler(func=lambda message_4: True)
    def x_sign(message_4):
        global x_s
        x_str = message_4.text
        x_s = str(x_str)
        bot.register_next_step_handler(message_4, y_sign)
        bot.send_message(chat_id, 'Пожалуйста, введите подпись для оси y')

    bot.register_next_step_handler(message, x_sign)

    def y_sign(message_5):
        global y_s
        y_str = message_5.text
        y_s = str(y_str)
        bot.send_message(chat_id, 'Пожалуйста, введите числовые значения координат по x через пробел')
        bot.register_next_step_handler(message_5, input_values)

    def input_values(message_6):
        global xvals_scatter
        try:
            x_text= message_6.text.split()
            xvals_scatter = [int(i) for i in x_text]
            bot.send_message(chat_id, 'Пожалуйста, введите числовые значения координат по y через пробел')
            bot.register_next_step_handler(message_6, input_names)

        except ValueError:
            bot.send_message(chat_id, 'Введены некорректные числовые значения. Повторите ввод.')
            bot.register_next_step_handler(message_6, input_values)

    def input_names(message_7):
        global yvals_scatter
        y_text = message_7.text.split()
        yvals_scatter = [int(i) for i in y_text]
        if len(xvals_scatter) == len(yvals_scatter):
            try:
                plt.figure()
                plt.title(title)
                plt.scatter(xvals_scatter, yvals_scatter)
                plt.xlabel(x_s)
                plt.ylabel(y_s)

                buf = io.BytesIO()
                plt.savefig(buf, format='png')
                buf.seek(0)
                plt.close()

                bot.send_photo(chat_id, photo=buf)

            except Exception as e:
                bot.send_message(chat_id, f"Произошла ошибка при создании диаграммы: {e}")
                return
        else:
            bot.send_message(chat_id,'Количество координат не совпадает!')
            return

#Функция для создания столбчатой диаграммы
def bar(message):
    title = message.text
    chat_id = message.chat.id
    bot.send_message(chat_id, 'Пожалуйста, введите подпись для оси x')
    @bot.message_handler(func=lambda message_8: True)
    def x_sign(message_8):
        global x_s_bar
        x_signs = message_8.text
        x_s_bar = str(x_signs)
        bot.register_next_step_handler(message_8, y_sign)
        bot.send_message(chat_id, 'Пожалуйста, введите подпись для оси y')

    bot.register_next_step_handler(message, x_sign)

    def y_sign(message_9):
        global y_s_bar
        y_sig = message_9.text
        y_s_bar = str(y_sig)
        bot.send_message(chat_id, 'Пожалуйста, выберите какой тип данных вы хотите заполнить для оси x (напишите в чат "текстовый" или "числовой")')
        bot.register_next_step_handler(message_9,checking_type)

    def checking_type(message_type):
        global check_message
        check_message = message_type.text.lower()
        if check_message!='текстовый' or check_message!='числовой':
            bot.send_message(chat_id,'Такого типа данных для столбчатой диаграммы нет!Введите заново "числовой"  или "текстовый"')
            bot.register_next_step_handler(message_type, checking_type)
        else:
            bot.send_message(chat_id, 'Пожалуйста, введите значения координат по x через пробел')
            bot.register_next_step_handler(message_type, input_values)

    def input_values(message_10):
        global xvals_bar
        x_text= message_10.text.split()
        if check_message == 'текстовый':
            try:
                xvals_bar = [str(i) for i in x_text]
            except ValueError:
                bot.send_message(chat_id, 'Неверный тип данных!')
                bot.send_message(chat_id,'Пожалуйста, выберите какой тип данных вы хотите заполнить для оси x (напишите в чат "текстовый" или "числовой")')
                bot.register_next_step_handler(message_10, checking_type)
        else:
            try:
                xvals_bar = [int(i) for i in x_text]
            except ValueError:
                bot.send_message(chat_id, 'Неверный тип данных!')
                bot.send_message(chat_id,'Пожалуйста, выберите какой тип данных вы хотите заполнить для оси x (напишите в чат "текстовый" или "числовой")')
                bot.register_next_step_handler(message_10, checking_type)

        bot.send_message(chat_id, 'Пожалуйста, введите значения координат по y через пробел')
        bot.register_next_step_handler(message_10, input_names)

    def input_names(message_11):
        global xvals_bar
        global yvals_bar
        y_text = message_11.text.split()
        if check_message == 'текстовый':
            try:
                yvals_bar = [int(i) for i in y_text]
            except ValueError:
                bot.send_message(chat_id, 'Неверный тип данных!')
                bot.send_message(chat_id,'Пожалуйста, выберите какой тип данных вы хотите заполнить для оси x (напишите в чат "текстовый" или "числовой")')
                bot.register_next_step_handler(message_11, checking_type)
        else:
            try:
                yvals_bar = [int(i) for i in y_text]
            except Exception as e:
                try:
                    yvals_bar = [str(i) for i in y_text]
                except Exception as e:
                    bot.send_message(chat_id, f'Произошла ошибка {e}')
            try:
                yvals_bar = [int(i) for i in y_text]
            except ValueError:
                bot.send_message(chat_id, 'Неверный тип данных!')
                bot.send_message(chat_id,'Пожалуйста, выберите какой тип данных вы хотите заполнить для оси x (напишите в чат "текстовый" или "числовой")')
                bot.register_next_step_handler(message_11, checking_type)

        if len(xvals_bar) == len(yvals_bar):

            try:
                plt.figure()
                plt.title(title)

                plt.bar(xvals_bar, yvals_bar, width=0.5, color='blue', edgecolor='black',)
                plt.xlabel(x_s_bar)
                plt.ylabel(y_s_bar)

                buf = io.BytesIO()
                plt.savefig(buf, format='png')
                buf.seek(0)
                plt.close()

                bot.send_photo(chat_id, photo=buf)

            except Exception as e:
                bot.send_message(chat_id, f"Произошла ошибка при создании диаграммы: {e}")
                return
        else:
            bot.send_message(chat_id,'Количество значений не совпадает!')
            return

bot.polling()



