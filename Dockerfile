FROM python:3.11-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY backend ./backend
COPY start.sh .

RUN chmod +x start.sh \
    && useradd --create-home appuser

USER appuser

EXPOSE 8001

CMD ["./start.sh"]
