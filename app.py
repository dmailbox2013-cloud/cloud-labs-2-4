from flask import Flask, jsonify

app = Flask(__name__)

@app.get("/")
def index():
    return """<!doctype html><html lang="ru"><meta charset="utf-8">
    <title>ЛР №2 — PaaS</title>
    <style>body{margin:12vh 10%;font:21px Arial;color:#17364a}
    h1{font-size:52px}a{color:#05765f}</style>
    <p>Облачные технологии · Лабораторная работа №2</p>
    <h1>Hello, PaaS!</h1><p>Легков Д.С. · Версия 1.0</p>
    <a href="/health">Проверить состояние приложения</a></html>"""

@app.get("/health")
def health():
    return jsonify(status="ok")

if __name__ == "__main__":
    app.run()
