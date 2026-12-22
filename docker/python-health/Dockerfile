FROM python:3.12-slim
LABEL org.opencontainers.image.title="python-health"
LABEL org.opencontainers.image.version="0.1.0"
LABEL org.opencontainers.image.description="Учебное Python health-check приложение"


WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .

USER 10001:10001
EXPOSE 8000

HEALTHCHECK --interval=10s --timeout=3s --start-period=3s --retries=3 \
	CMD ["python", "-c", "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/ready', timeout=2)"]

CMD ["python", "app.py"]
