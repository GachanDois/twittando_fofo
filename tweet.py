import os
import json
import random
import schedule
import time
import tweepy
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

API_KEY             = os.environ["TWITTER_API_KEY"]
API_SECRET          = os.environ["TWITTER_API_SECRET"]
ACCESS_TOKEN        = os.environ["TWITTER_ACCESS_TOKEN"]
ACCESS_TOKEN_SECRET = os.environ["TWITTER_ACCESS_TOKEN_SECRET"]

TWEETS_FILE = os.environ.get("TWEETS_FILE", "tweets.json")

def load_tweets():
    with open(TWEETS_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def save_tweets(tweets):
    with open(TWEETS_FILE, "w", encoding="utf-8") as f:
        json.dump(tweets, f, ensure_ascii=False, indent=2)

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
        print(f"[{datetime.now()}] ⚠️ Lista de tweets vazia! Adicione mais no tweets.json.")
        return

    # Sorteia índice aleatório
    index = random.randint(0, len(tweets) - 1)
    tweet_text = tweets[index]

    try:
        client = get_client()
        response = client.create_tweet(text=tweet_text)
        print(f"[{datetime.now()}] ✅ Tweet postado (id={response.data['id']}): {tweet_text}")

        # Remove o tweet postado da lista e salva
        tweets.pop(index)
        save_tweets(tweets)
        print(f"[{datetime.now()}] 🗑️ Tweet removido da lista. Restam {len(tweets)} tweets.")

    except Exception as e:
        print(f"[{datetime.now()}] ❌ Erro ao postar tweet: {e}")

# Posta imediatamente 1x pra testar
#print("🚀 Postando tweet de teste agora...")
#post_tweet()

# Agendado todo dia às 20h
schedule.every().day.at("23:00").do(post_tweet)
print("📅 Tweet agendado para 20:00 todos os dias.")
print("🤖 Bot rodando. Aguardando horário agendado...")

while True:
    schedule.run_pending()
    time.sleep(30)