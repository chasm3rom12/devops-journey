#!/bin/bash
set -euo pipefail

URL="http://127.0.0.1:8086/health"

# -s: silent, -f: fail on HTTP error, -o /dev/null: не качать тело
if curl -s -f -o /dev/null "$URL"; then
	echo "Сервис здоров"
	exit 0
else
	echo "Сервис недоступен"
	exit 1
fi
