#!/bin/bash
# ================================================
#  DS Math Pro — Learning Management System
#  Запуск одной командой!
# ================================================

echo ""
echo "╔══════════════════════════════════════════╗"
echo "║   DS Math Pro — Learning Management      ║"
echo "║   Подготовка к запуску...                 ║"
echo "╚══════════════════════════════════════════╝"
echo ""

# Определяем директорию скрипта
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
APP_DIR="$SCRIPT_DIR/lms_app"
VENV_DIR="$APP_DIR/.venv"

# Создаём виртуальную среду если нет
if [ ! -d "$VENV_DIR" ]; then
    echo "📦 Создаю виртуальную среду..."
    python3 -m venv "$VENV_DIR"
    echo "✅ Виртуальная среда создана"
fi

# Активируем
source "$VENV_DIR/bin/activate"

# Устанавливаем зависимости
echo "📦 Проверяю зависимости..."
pip install -q -r "$APP_DIR/requirements.txt" 2>/dev/null

echo ""
echo "🚀 Запускаю приложение..."
echo "   Открой в браузере: http://localhost:5000"
echo "   Для остановки нажми Ctrl+C"
echo ""

# Запускаем
cd "$APP_DIR"
python3 app.py
