# Docker-практика на Beelink

- Nginx в Compose отдавал страницу через localhost.
- Health check стал healthy.
- Проверил `restart: unless-stopped`: после завершения процесса nginx контейнер перезапустился.
- Контейнеры и сеть учебного Compose-стенда удалены через `docker compose down`.


