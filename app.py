from flask import Flask, render_template, request, jsonify
import random
from datetime import datetime

app = Flask(__name__)

predictions = [
    "Сегодня вам невероятно повезёт!",
    "Вас посетит гениальная идея!",
    "Финансовый успех уже на подходе. Смело действуйте.",
    "Скоро вы встретите человека, который изменит вашу жизнь.",
    "Расслабьтесь и отдохните. Все проблемы решатся сами собой.",
    "Ваши усилия принесут плоды уже на этой неделе.",
    "ожидается приятный сюрприз!",
    "Звёзды говорят: пора выйти из зоны комфорта!",
    "Старое знакомство принесёт новые возможности.",
    "Готовьтесь праздновать — скоро будет повод!",
    "Прислушайтесь к интуиции сегодня вечером.",
    "Творческий прорыв случится, если начнёте действовать сейчас.",
    "Вы ближе к цели, чем думаете.",
    "Знание, полученное сегодня, окупится в будущем.",
    "Смелое решение приведёт к успеху.",
    "Ваша уникальность — ваша сила. Не бойтесь выделяться.",
    "Вселенная готовит вам подарок!",
    "Начни с малого сегодня, и результат поразит тебе завтра.",
]

epic_predictions = [
    "Сила течёт сквозь тебя. Ты — проводник великих изменений!",
    "до конца года ты достигнешь того, о чём давно мечтал.",
    "Тебя ждёт испытание. Преодолеешь его — станешь легендой!",
    "Ты — главный герой. Следующая глава будет лучшей",
    "Вселенная смотрит на тебя с восхищением. Не подведи."
]

coin_sides = ["Орёл", "Решка"]


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/coin')
def coin():
    return render_template('coin.html')


@app.route('/oracle')
def oracle():
    return render_template('oracle.html')


@app.route('/get_prediction')
def get_prediction():
    mode = request.args.get('mode', 'normal')

    if mode == 'epic':
        prediction = random.choice(epic_predictions)
    else:
        prediction = random.choice(predictions)

    return jsonify({
        'prediction': prediction
    })


@app.route('/flip_coin')
def flip_coin():
    result = random.choice(coin_sides)
    return jsonify({
        'result': result
    })


if __name__ == '__main__':
    app.run(host='127.0.0.1', port=8080)
