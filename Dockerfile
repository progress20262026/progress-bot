FROM python:3.11-slim
WORKDIR /app
COPY . .
RUN pip install python-telegram-bot==22.0
CMD ["python", "bot.py"]
