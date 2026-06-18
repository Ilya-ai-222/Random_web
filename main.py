from flask import Flask
import random

app = Flask(__name__)

money = ["Орёл🪙", "Решка🪙"]

baraban = ["Ты выжил!🔫","Ты выжил!🔫","Ты выжил!🔫","Ты выжил!🔫","Ты выжил!🔫","Ты проиграл...🪦"]


@app.route("/")
def rrr():
    return '<h1>Random____🎲____machine</h1><a href="/random_money">Орел или решка?</a><a href="/random_number">Случайое число от 1 до ???</a><a href="/ruletka">Русская рулетка!</a>'

@app.route("/random_money")
def rando():
    return f'<h2>Выпало:{random.choice(money)}</h2>'

@app.route("/random_number")
def number():
    return f'<h2>Выпало:{random.randint(0,13894023)}</h2>'

@app.route("/ruletka")
def rul():
    return f'<h2>{random.choice(baraban)}</h2>'

app.run(debug=True)