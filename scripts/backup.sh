#!/bin/bash
set -euo pipefail

SOURCE_DIR="$1" 	# Что бэкапим
BACKUP_DIR="$2"		# Куда
DATE=$(date +%Y-%m-%d_%H-%M-%s)
BACKUP_FILE="$BACKUP_DIR/backup_$DATE.tar.gz"

# Создаем архив
tar -czf "$BACKUP_FILE" "$SOURCE_DIR"
echo "Бэкап создан: $BACKUP_FILE"

# Ротация: оставляем только 5 последних бэкапов
ls -t "$BACKUP_DIR"/backup_*.tar.gz | tail -n +6 | xargs -r rm
echo "Старые бэкапы удалены"
