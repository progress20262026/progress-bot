FROM python:3.11-slim
WORKDIR /app
COPY bot.py .
RUN pip install python-telegram-bot==22.0
CMD ["python", "bot.py"]
