# 🤖 AI Quiz — Викторина с прогнозом погоды

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue)](https://python.org)
[![Flask](https://img.shields.io/badge/Flask-2.0%2B-green)](https://flask.palletsprojects.com)
[![React](https://img.shields.io/badge/React-19-61DAFB?logo=react)](https://react.dev)
[![Vite](https://img.shields.io/badge/Vite-7-646CFF?logo=vite)](https://vitejs.dev)

Интерактивная веб-викторина по искусственному интеллекту и машинному обучению с системой авторизации, таблицей лидеров и интеграцией прогноза погоды.

## ✨ Функционал

- 🧠 **AI-викторина** — 5+ вопросов по NLP, Computer Vision, Deep Learning
- 🔐 **Авторизация** — регистрация/вход с хешированием паролей (Werkzeug)
- 🏆 **Таблица лидеров** — топ-10 игроков по очкам
- 🌤️ **Прогноз погоды** — интеграция OpenWeatherMap (3-дневный прогноз)
- ⚡ **SPA-интерфейс** — React + Vite + Tailwind CSS
- 🎮 **Игровая механика** — случайные вопросы, система очков, сессии

## 🛠 Технологии

**Backend:**
- Flask + Flask-SQLAlchemy + Flask-Login
- SQLite (база данных)
- OpenWeatherMap API

**Frontend:**
- React 19 + TypeScript
- Vite 7 (сборка)
- Tailwind CSS 4 (стилизация)
- Jinja2 (шаблоны для базовой разметки)

## 🚀 Запуск проекта

### 1. Backend (Flask)

```bash
# Создание виртуального окружения
python -m venv venv
source venv/bin/activate  # Linux/Mac
# или venv\Scripts\activate  # Windows

# Установка зависимостей
pip install flask flask-sqlalchemy flask-login werkzeug requests

# Запуск
python app.py
```

Сервер запустится на `http://localhost:5000`

> ⚠️ **Важно:** В коде захардкожен API-ключ OpenWeatherMap. Для продакшена вынесите его в `.env` файл!

### 2. Frontend (React + Vite)

```bash
cd frontend

# Установка зависимостей (из package-lock.json)
npm install

# Запуск dev-сервера
npm run dev
```

Фронтенд запустится на `http://localhost:5173`

### 3. Сборка для продакшена

```bash
cd frontend
npm run build
# Статические файлы попадут в dist/, который можно раздавать через Flask
```

## 🔌 API Endpoints

| Метод | Путь | Описание |
|-------|------|----------|
| `GET` | `/` | Главная страница |
| `GET/POST` | `/register` | Регистрация |
| `GET/POST` | `/login` | Авторизация |
| `GET` | `/logout` | Выход |
| `GET` | `/quiz` | Страница викторины |
| `GET` | `/get_question` | Получить случайный вопрос (JSON) |
| `POST` | `/submit_answer` | Отправить ответ (JSON) |
| `GET` | `/leaderboard` | Таблица лидеров |
| `POST` | `/weather` | Прогноз погоды по городу |

## 🎯 Как работает викторина

1. Пользователь авторизуется (сессия Flask-Login)
2. При входе в `/quiz` загружается React-приложение внутри Jinja2-шаблона
3. Frontend запрашивает вопросы через `/get_question`
4. Ответы проверяются через `/submit_answer` (+10 очков за правильный)
5. Использованные вопросы сохраняются в сессии (не повторяются)
6. После исчерпания вопросов — сообщение о завершении

## ⚠️ Безопасность (TODO)

- [ ] Вынести `SECRET_KEY` в переменные окружения
- [ ] Вынести `API_KEY` погоды в `.env`
- [ ] Добавить защиту от CSRF для форм
- [ ] Добавить rate limiting на API
- [ ] Валидация сложности пароля при регистрации

## 📝 Пример запроса к API погоды

```bash
curl -X POST http://localhost:5000/weather \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "city=Москва"
```

Ответ:
```json
[
  {
    "day_name": "Monday",
    "date": "15.01",
    "temp_day": -5,
    "temp_night": -12
  }
]
```

## 👩‍💻 Автор

**Angelina Khalueva**
- GitHub: [@AngelinaKhalueva](https://github.com/AngelinaKhalueva)

## 📄 Лицензия

MIT License
