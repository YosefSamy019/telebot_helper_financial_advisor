import requests
import telebot
from telebot.types import ReplyKeyboardMarkup, KeyboardButton
import config as config
import consants as constants
import db
import garbage_handler as garbage

bot = telebot.TeleBot(config.BOT_TOKEN)


def main():
    print('DB ...')
    db.init()

    print("Bot started")
    bot.polling()


@bot.message_handler(commands=[constants.CMD_START])
def start(message):
    user_id = message.from_user.id

    bot.reply_to(message, constants.WELCOME_MESSAGE.strip(), reply_markup=_create_reply_kb())

    if user_id in constants.ADMINS_IDs:
        bot.reply_to(message, constants.WELCOME_ADMIN_MESSAGE.strip())


@bot.message_handler(commands=[constants.CMD_HELP])
def help(message):
    bot.reply_to(message, constants.WELCOME_MESSAGE.strip())


@bot.message_handler(commands=[constants.CMD_GENERATE_REPORT])
def generate_report(message):
    user_id = message.from_user.id

    return_msg, return_path = db.export_html_report(user_id)

    bot.reply_to(message, str(return_msg))

    if return_path is not None:
        with open(return_path, 'rb') as f:
            bot.send_document(message.chat.id, f)

        garbage.free(return_path)


@bot.message_handler(commands=[constants.CMD_SHOW_DATA])
def show_data(message):
    user_id = message.from_user.id

    return_msg, return_list = db.read_data(user_id)

    bot.reply_to(message, str(return_msg))

    if len(return_list) == 0:
        return
    # Send data in many msgs
    min_i = 0
    while min_i < len(return_list):
        max_i = min(len(return_list), min_i + 10)
        bot.reply_to(message, "\n\n".join(return_list[min_i:max_i]))
        min_i = max_i


@bot.message_handler(commands=[constants.CMD_SHOW_CSV])
def show_csv(message):
    user_id = message.from_user.id
    return_msg, return_path = db.export_data(user_id)

    bot.reply_to(message, return_msg)

    if return_path is not None:
        with open(return_path, 'rb') as f:
            bot.send_document(message.chat.id, f)

        garbage.free(return_path)


@bot.message_handler(content_types=['text'])
def text_handler(message):
    msg_text = message.text
    answer_prompt, answer_type, answer_response = send_prompt_local(prompt_str=msg_text)

    return_msg = f"""
Echo Prompt: {answer_prompt}
Answer Type: {answer_type}

Answer Response: 
"""
    for answer in answer_response:
        return_msg += f"\t Partner: {answer.get('partner_person')}\n"
        return_msg += f"\t Target: {answer.get('target')}\n"
        return_msg += f"\t Value: {answer.get('value')}\n"
        return_msg += '\n'

        db.add_entry(
            user_id=message.from_user.id,
            partner_person=answer.get('partner_person'),
            target=answer.get('target'),
            value=answer.get('value'),
        )

    bot.reply_to(message, return_msg.strip())


@bot.message_handler(content_types=['voice'])
def audio_handler(message):
    file_id = message.voice.file_id
    file_info = bot.get_file(file_id)

    voice_url = f"https://api.telegram.org/file/bot{config.BOT_TOKEN}/{file_info.file_path}"

    answer_prompt, answer_type, answer_response = send_prompt_local(record_url=voice_url)

    return_msg = f"""
Echo Prompt: {answer_prompt}
Answer Type: {answer_type}

Answer Response: 
    """
    if len(answer_response) == 0:
        return_msg += f"\t No Answer returned\n"

    for answer in answer_response:
        return_msg += f"\t Partner: {answer.get('partner_person')}\n"
        return_msg += f"\t Target: {answer.get('target')}\n"
        return_msg += f"\t Value: {answer.get('value')}\n"
        return_msg += '\n'

        db.add_entry(
            user_id=message.from_user.id,
            partner_person=answer.get('partner_person'),
            target=answer.get('target'),
            value=answer.get('value'),
        )

    bot.reply_to(message, return_msg.strip())

def _create_reply_kb():
    kb = ReplyKeyboardMarkup(row_width=1, resize_keyboard=True)

    for cmd_i in constants.get_all_cmd():
        kb.add(KeyboardButton(f'/{cmd_i}'))

    return kb


def send_prompt_local(prompt_str=None, record_url=None):
    try:
        # Your public URL: https://d52f62a46498.ngrok-free.app

        URL = constants.NG_ROK + '/generate'
        headers = {"Authorization": "Bearer secret123"}
        payload = {
            "prompt": prompt_str,
            "record_url": record_url
        }

        res = requests.post(URL, headers=headers, json=payload)
        answer = res.json()
        assert answer is not None, Exception("Answer is None")

        answer_type = answer.get('type')
        answer_response = answer.get('response', [])
        answer_prompt = answer.get('prompt')

        if answer_response is None:
            answer_response = []

        return answer_prompt, answer_type, answer_response

    except Exception as e:
        return f"❌ An error occurred:\n{str(e)}", 3, {}


if __name__ == "__main__":
    main()
