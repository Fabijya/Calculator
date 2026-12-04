from flask import Flask, request
import os

app = Flask(__name__)

@app.route('/')
def calc():
    # Упрощенно: получение параметров a, b, op из URL
    a = request.args.get('a', 0, type=float)
    b = request.args.get('b', 0, type=float)
    op = request.args.get('op', '+')
    if op == '+': res = a + b
    elif op == '-': res = a - b
    elif op == '*': res = a * b
    elif op == '/' and b != 0: res = a / b
    else: res = "Error"
    return f"Result: {res}"

if __name__ == '__main__':
    # ВАЖНО: привязка к 0.0.0.0 и использование переменной окружения PORT
    port = int(os.environ.get('PORT', 10000))
    app.run(host='0.0.0.0', port=port)