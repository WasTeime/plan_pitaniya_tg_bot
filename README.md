# Nutrition Bot

Телеграм-бот для плана питания на aiogram 3.x.

## Быстрый старт

### 1. Клонировать / распаковать проект

```
cd nutrition_bot
```

### 2. Создать виртуальное окружение

```bash
python -m venv .venv
source .venv/bin/activate        # Linux/macOS
.venv\Scripts\activate           # Windows
```

### 3. Установить зависимости

```bash
pip install -r requirements.txt
```

### 4. Создать файл `.env`

Скопируй `.env.example` в `.env` и вставь токен бота:

```bash
cp .env.example .env
```

Открой `.env` и замени `your_token_here` на реальный токен от [@BotFather](https://t.me/BotFather).

### 5. Запустить бота

```bash
python bot.py
```

## Структура проекта

```
nutrition_bot/
├── bot.py           # точка входа
├── config.py        # загрузка токена из .env
├── data.py          # все данные о еде
├── keyboards.py     # инлайн-клавиатуры
├── handlers/
│   ├── start.py     # /start и возврат в меню
│   ├── meals.py     # завтрак, обед, ужин, перекусы
│   └── extras.py    # покупки, готовка, нет времени
├── .env             # токен (не коммитить!)
├── .env.example     # шаблон
└── requirements.txt
```

## Команды бота

| Команда | Описание |
|---------|----------|
| `/start` | Открыть главное меню |

---

## Деплой на VPS

### Один раз на сервере — создать папку и дать права

```bash
ssh user@your-vps
sudo mkdir -p /opt/nutrition_bot
sudo chown $(whoami):$(whoami) /opt/nutrition_bot
exit
```

### Залить бота и запустить сервис

```bash
# Сделать скрипт исполняемым (один раз)
chmod +x deploy.sh

# Деплой
./deploy.sh user@your-vps-ip
```

Скрипт сам:
- скопирует файлы через `rsync`
- создаст `.venv` и установит зависимости
- зарегистрирует и запустит `systemd`-сервис

### Вставить токен на сервере (первый деплой)

```bash
ssh user@your-vps
nano /opt/nutrition_bot/.env
# вписать: BOT_TOKEN=1234567890:ABC...
```

Затем перезапустить:

```bash
sudo systemctl restart nutrition_bot
```

### Полезные команды на сервере

```bash
# Логи в реальном времени
journalctl -u nutrition_bot -f

# Статус
systemctl status nutrition_bot

# Перезапуск
sudo systemctl restart nutrition_bot

# Остановить
sudo systemctl stop nutrition_bot
```

### Повторный деплой после изменений в коде

```bash
./deploy.sh user@your-vps-ip
```

Сервис перезапустится автоматически.
