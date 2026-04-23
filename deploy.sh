#!/usr/bin/env bash
# Использование: ./deploy.sh user@your-vps-ip
# Пример:        ./deploy.sh root@123.45.67.89

set -e

REMOTE="${1:?Укажи адрес сервера: ./deploy.sh user@host}"
REMOTE_DIR="/opt/nutrition_bot"
SERVICE="nutrition_bot"

echo "==> Заливаем файлы на $REMOTE:$REMOTE_DIR"
rsync -avz --exclude='.venv' --exclude='__pycache__' --exclude='.env' \
  ./ "$REMOTE:$REMOTE_DIR/"

echo "==> Настройка на сервере..."
ssh "$REMOTE" bash <<EOF
set -e

cd "$REMOTE_DIR"

# Виртуальное окружение
if [ ! -d .venv ]; then
  python3 -m venv .venv
  echo "  venv создан"
fi

.venv/bin/pip install -q --upgrade pip
.venv/bin/pip install -q -r requirements.txt
echo "  Зависимости установлены"

# Создать .env если его нет
if [ ! -f .env ]; then
  cp .env.example .env
  echo ""
  echo "  !! Файл .env создан из примера."
  echo "  !! Открой его и вставь BOT_TOKEN:"
  echo "  !! nano $REMOTE_DIR/.env"
  echo ""
fi

# Права
chown -R \$(whoami):\$(whoami) "$REMOTE_DIR"

# Установить и запустить сервис
cp "$REMOTE_DIR/nutrition_bot.service" /etc/systemd/system/
sed -i "s|User=botuser|User=\$(whoami)|" /etc/systemd/system/nutrition_bot.service
systemctl daemon-reload
systemctl enable "$SERVICE"
systemctl restart "$SERVICE"

echo ""
echo "==> Статус сервиса:"
systemctl status "$SERVICE" --no-pager -l
EOF

echo ""
echo "==> Готово! Логи: ssh $REMOTE 'journalctl -u $SERVICE -f'"
