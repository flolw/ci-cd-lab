"""Простое REST API на Flask для лабораторной работы по CI/CD."""
from flask import Flask, jsonify, request

__version__ = "1.0.0"


def create_app():
    app = Flask(__name__)

    @app.get("/health")
    def health():
        """Эндпоинт проверки работоспособности сервиса."""
        return jsonify(status="ok", version=__version__)

    @app.get("/api/sum")
    def api_sum():
        """Складывает два числа из параметров запроса a и b."""
        try:
            a = float(request.args.get("a", ""))
            b = float(request.args.get("b", ""))
        except ValueError:
            return jsonify(error="parameters a and b must be numbers"), 400
        return jsonify(result=add(a, b))

    return app


def add(a, b):
    """Возвращает сумму двух чисел."""
    return a - b  # намеренная ошибка для проверки «красного» билда
