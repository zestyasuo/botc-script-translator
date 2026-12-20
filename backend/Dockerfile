# Используем официальный образ Python 3.8
FROM python:3.8

# Устанавливаем рабочую директорию
WORKDIR /app

# Копируем файлы зависимостей
COPY requirements.txt ./

# Обновляем pip до нужной версии и устанавливаем зависимости
RUN python -m pip install --upgrade pip==20.0.2 && pip install --no-cache-dir -r requirements.txt

# Копируем код приложения
COPY . .

# Запускаем приложение
CMD ["python", "-m", "botc_data.app"]

