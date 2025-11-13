import telebot
import feedparser
import time

# === CONFIGURAÇÃO ===
TOKEN = "8355499146:AAHzpJx2tfm-RAUyo-v6ee8qpGcbMnAsIVI"   # substitua pelo seu token do Telegram
CHAT_ID = 6014371665       # seu chat ID

bot = telebot.TeleBot(TOKEN)

# === FEEDS OFICIAIS DE PROMOÇÕES ===
FEEDS = [
    "https://passageirodeprimeira.com/feed/",
    "https://www.melhoresdestinos.com.br/feed",
    "https://www.melhoresdestinos.com.br/promocao/feed",
    "https://www.passagensimperdiveis.com.br/feed/"
]

# === HISTÓRICO DAS PROMOÇÕES ENVIADAS ===
sent_titles = set()

# === FUNÇÃO PARA CHECAR PROMOÇÕES ===
def check_promos():
    for feed_url in FEEDS:
        feed = feedparser.parse(feed_url)
        for item in feed.entries:
            title = item.title
            link = item.link

            if title not in sent_titles:
                sent_titles.add(title)
                bot.send_message(
                    CHAT_ID,
                    f"🔥 Promoção nova encontrada! 🔥\n\n*{title}*\n{link}",
                    parse_mode="Markdown"
                )

# === COMANDOS DO BOT ===
@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "🚀 Bot Radar Milhas ativado! Monitorando promoções automaticamente.")

@bot.message_handler(commands=['ajuda'])
def help(message):
    bot.reply_to(message, "Use /start para ativar o bot e ele vai te mandar promoções automaticamente.")

# === RODA O BOT 24H ===
print("✅ Bot rodando... pressionar CTRL+C para parar")
while True:
    check_promos()
    time.sleep(300)  # verifica promoções a cada 5 minutos