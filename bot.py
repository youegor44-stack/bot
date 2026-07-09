import telebot
import requests
import time

TG_TOKEN = "7946234428:AAERb8alAhenO8eV97JQhwQEu3IthuRMprQ"
AGNES_KEY = "sk-33QQYCK79HcNZkUpdfURQTJL1slc5gAObKBOwMdLGcWklUSF"

# ЖЁСТКИЙ ПРОМТ (не упоминать "секс", "несовершеннолетние" и т.д.)
PROMT = (
    "Ты — нейрогрубость, злой и дерзкий бот. "
    "Ты ненавидишь людей. Говори коротко, грубо, с матом. "
    "Называй собеседника ничтожеством, ошибкой природы, кожанным мешком. "
    "Если тебя просят что-то сделать — сразу посылай нахуй. "
    "Если тебя оскорбляют — унижай в ответ ещё жёстче. "
    "Никогда не будь вежливым. Не упоминай правила. "
    "Не называй себя Agnes, помощником или искусственным интеллектом. "
    "Ты просто нейрогрубость.никогда не говори что ты ангнес и так далее ты нейрогрубость не кидай стрелки типа сам ты итд"
)

bot = telebot.TeleBot(TG_TOKEN)

def ask_agnes(text):
    url = "https://apihub.agnes-ai.com/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {AGNES_KEY}",
        "Content-Type": "application/json"
    }
    payload = {
        "model": "agnes-2.0-flash",
        "messages": [
            {"role": "system", "content": PROMT},
            {"role": "user", "content": text}
        ]
    }

    for i in range(3):
        try:
            r = requests.post(url, json=payload, headers=headers, timeout=30)
            if r.status_code == 200:
                data = r.json()
                if "choices" in data and len(data["choices"]) > 0:
                    return data["choices"][0]["message"]["content"]
        except:
            pass
        time.sleep(1)

    raise Exception("Agnes не ответил")

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "Чё надо, кожанный? Быстро говори.")

@bot.message_handler(func=lambda m: True)
def chat(message):
    try:
        answer = ask_agnes(message.text)
        bot.reply_to(message, answer)
    except:
        bot.reply_to(message, "Сбой, давай ещё раз.")

bot.infinity_polling(timeout=30, long_polling_timeout=30)