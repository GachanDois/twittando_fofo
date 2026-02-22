FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY tweet.py .
COPY tweets.json .

CMD ["python", "-u", "tweet.py"]