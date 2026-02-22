import os
import json
import random
import schedule
import time
import tweepy
from datetime import datetime

# --- Credenciais via variáveis de ambiente ---
API_KEY             = os.environ["TWITTER_API_KEY"]
API_SECRET          = os.environ["TWITTER_API_SECRET"]
ACCESS_TOKEN        = os.environ["TWITTER_ACCESS_TOKEN"]
ACCESS_TOKEN_SECRET = os.environ["TWITTER_ACCESS_TOKEN_SECRET"]

# --- Carrega tweets do arquivo JSON ---
TWEETS_FILE = os.environ.get("TWEETS_FILE", "tweets.json")

def load_tweets():
    with open(TWEETS_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def get_client():
    return tweepy.Client(
        consumer_key=API_KEY,
        consumer_secret=API_SECRET,
        access_token=ACCESS_TOKEN,
        access_token_secret=ACCESS_TOKEN_SECRET,
    )

def post_tweet():
    tweets = load_tweets()
    if not tweets:
        print("Nenhum tweet encontrado no arquivo.")
        return

    # Escolhe tweet aleatório (ou pode ser sequencial, ver abaixo)
    tweet_text = random.choice(tweets)

    try:
        client = get_client()
        response = client.create_tweet(text=tweet_text)
        print(f"[{datetime.now()}] Tweet postado (id={response.data['id']}): {tweet_text}")
    except Exception as e:
        print(f"[{datetime.now()}] Erro ao postar tweet: {e}")

# --- Configuração dos horários ---
# Edite os horários abaixo (formato HH:MM, fuso do servidor)
SCHEDULED_TIMES = os.environ.get("SCHEDULED_TIMES", "09:00,18:00").split(",")

for t in SCHEDULED_TIMES:
    t = t.strip()
    schedule.every().day.at(t).do(post_tweet)
    print(f"Tweet agendado para {t} todos os dias.")

print("Bot iniciado. Aguardando horários agendados...")

while True:
    schedule.run_pending()
    time.sleep(30)