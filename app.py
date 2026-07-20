from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_login import (
    LoginManager,
    UserMixin,
    login_user,
    login_required,
    logout_user,
    current_user
)
from flask import session

from werkzeug.security import (
    generate_password_hash,
    check_password_hash
)

import requests
import random
from datetime import datetime

# ====================================================
# APP CONFIG
# ====================================================

app = Flask(__name__)
app.config['SECRET_KEY'] = 'super_secret_key_2026'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///quiz.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

login_manager = LoginManager(app)
login_manager.login_view = 'login'


# ====================================================
# MODELS
# ====================================================

class User(UserMixin, db.Model):
    id = db.Column(
        db.Integer,
        primary_key=True
    )

    username = db.Column(
        db.String(80),
        unique=True,
        nullable=False
    )

    password_hash = db.Column(
        db.String(255),
        nullable=False
    )

    display_name = db.Column(
        db.String(80),
        unique=True,
        nullable=False
    )

    total_score = db.Column(
        db.Integer,
        default=0
    )


class Question(db.Model):
    id = db.Column(
        db.Integer,
        primary_key=True
    )

    question_text = db.Column(
        db.String(500),
        nullable=False
    )

    option1 = db.Column(
        db.String(200),
        nullable=False
    )

    option2 = db.Column(
        db.String(200),
        nullable=False
    )

    option3 = db.Column(
        db.String(200),
        nullable=False
    )

    option4 = db.Column(
        db.String(200),
        nullable=False
    )

    correct_option = db.Column(
        db.Integer,
        nullable=False
    )


# ====================================================
# LOGIN MANAGER
# ====================================================

@login_manager.user_loader
def load_user(user_id):
    return db.session.get(
        User,
        int(user_id)
    )


# ====================================================
# INIT QUESTIONS
# ====================================================

def init_questions():
    if Question.query.count() > 0:
        return

    questions = [
        {
            "q": "Что означает NLP?",
            "o1": "Natural Language Processing",
            "o2": "New Learning Program",
            "o3": "Neural Logic Process",
            "o4": "Network Learning Python",
            "correct": 1
        },

        {
            "q": "Какая библиотека используется для Computer Vision?",
            "o1": "Pandas",
            "o2": "OpenCV",
            "o3": "Flask",
            "o4": "SQLAlchemy",
            "correct": 2
        },

        {
            "q": "Какая библиотека популярна для Deep Learning?",
            "o1": "TensorFlow",
            "o2": "BeautifulSoup",
            "o3": "Requests",
            "o4": "SQLite",
            "correct": 1
        },

        {
            "q": "Что такое Keras?",
            "o1": "Игровой движок",
            "o2": "API для нейросетей",
            "o3": "Язык программирования",
            "o4": "СУБД",
            "correct": 2
        },

        {
            "q": "Какой тип обучения использует награды?",
            "o1": "Supervised Learning",
            "o2": "Unsupervised Learning",
            "o3": "Reinforcement Learning",
            "o4": "Static Learning",
            "correct": 3
        }
    ]

    for q in questions:
        question = Question(

            question_text=q['q'],
            option1=q['o1'],
            option2=q['o2'],
            option3=q['o3'],
            option4=q['o4'],
            correct_option=q['correct']
        )

        db.session.add(question)
    db.session.commit()


# ====================================================
# ROUTES
# ====================================================

@app.route('/')
def home():
    return render_template(
        'home.html'
    )


# ====================================================
# WEATHER API
# ====================================================

@app.route('/weather', methods=['POST'])
def weather():
    city = request.form.get('city')
    api_key = 'e05fc3b87106d8e058542338191b643e'
    url = (
        f'https://api.openweathermap.org/data/2.5/forecast'
        f'?q={city}'
        f'&appid={api_key}'
        f'&units=metric'
        f'&lang=ru'
    )

    try:
        response = requests.get(
            url,
            timeout=5
        )

        data = response.json()
        print(data)

        if response.status_code != 200:
            return jsonify({
                "error": data.get(
                    'message',
                    'Ошибка API'
                )
            })

        result = []
        used_days = set()

        for item in data['list']:

            dt = datetime.fromtimestamp(
                item['dt']
            )
            day = dt.date()

            if day in used_days:
                continue

            used_days.add(day)

            result.append({
                "day_name":
                    dt.strftime('%A'),
                "date":
                    dt.strftime('%d.%m'),
                "temp_day":
                    round(item['main']['temp']),
                "temp_night":
                    round(item['main']['temp_min'])
            })

            if len(result) >= 3:
                break

        return jsonify(result)

    except Exception as e:
        print(e)
        return jsonify({
            "error": "Ошибка сервера"
        })


# ====================================================
# REGISTER
# ====================================================

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        confirm = request.form['confirm']
        display_name = request.form['display_name']

        if password != confirm:
            flash('Пароли не совпадают')

            return redirect(
                url_for('register')
            )

        existing_user = User.query.filter_by(
            username=username
        ).first()

        existing_name = User.query.filter_by(
            display_name=display_name
        ).first()

        if existing_user:
            flash('Логин уже занят')
            return redirect(
                url_for('register')
            )

        if existing_name:
            flash('Имя уже занято')
            return redirect(
                url_for('register')
            )

        new_user = User(
            username=username,
            password_hash=generate_password_hash(password),
            display_name=display_name
        )
        db.session.add(new_user)
        db.session.commit()
        flash('Регистрация успешна')

        return redirect(
            url_for('login')
        )

    return render_template(
        'register.html'
    )


# ====================================================
# LOGIN
# ====================================================

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        user = User.query.filter_by(
            username=username
        ).first()

        if not user:
            flash('Пользователь не найден')

            return redirect(
                url_for('login')
            )

        if not check_password_hash(
                user.password_hash,
                password
        ):
            flash('Неверный пароль')

            return redirect(
                url_for('login')
            )

        login_user(user)
        flash('Вы вошли в аккаунт')

        return redirect(
            url_for('quiz')
        )

    return render_template(
        'login.html'
    )


# ====================================================
# LOGOUT
# ====================================================

@app.route('/logout')
@login_required
def logout():
    logout_user()
    flash('Вы вышли из аккаунта')

    return redirect(
        url_for('home')
    )


# ====================================================
# QUIZ PAGE
# ====================================================

@app.route('/quiz')
@login_required
def quiz():
    return render_template(
        'quiz.html'
    )


# ====================================================
# GET QUESTION
# ====================================================


@app.route('/get_question')
@login_required
def get_question():
    if 'used_questions' not in session:
        session['used_questions'] = []

    used_questions = session['used_questions']

    questions = Question.query.filter(
        ~Question.id.in_(used_questions)
    ).all()

    if not questions:
        session['used_questions'] = []

        return jsonify({
            "finished": True,
            "message": "Викторина завершена!"
        })

    q = random.choice(questions)
    used_questions.append(q.id)
    session['used_questions'] = used_questions

    return jsonify({
        "id": q.id,
        "question": q.question_text,
        "options": [
            q.option1,
            q.option2,
            q.option3,
            q.option4
        ]
    })


# ====================================================
# SUBMIT ANSWER
# ====================================================

@app.route('/submit_answer', methods=['POST'])
@login_required
def submit_answer():
    data = request.json

    question_id = data.get(
        'question_id'
    )

    selected = data.get(
        'selected'
    )

    question = db.session.get(
        Question,
        question_id
    )

    if not question:
        return jsonify({
            "error": "Вопрос не найден"
        })

    is_correct = (
            selected ==
            question.correct_option
    )

    if is_correct:
        current_user.total_score += 10
        db.session.commit()

    return jsonify({
        "correct":
            is_correct,
        "score":
            current_user.total_score
    })


# ====================================================
# LEADERBOARD
# ====================================================

@app.route('/leaderboard')
def leaderboard():
    users = User.query.order_by(
        User.total_score.desc()
    ).limit(10).all()

    return render_template(
        'leaderboard.html',
        users=users
    )


# ====================================================
# MAIN
# ====================================================

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        init_questions()
