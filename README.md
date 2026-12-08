# ci-cd-lab

Простое REST API на Flask с настроенным CI-конвейером GitHub Actions
(лабораторная работа «Continuous Integration и Continuous Delivery»).

## Эндпоинты
- `GET /health` — проверка работоспособности: `{"status": "ok", "version": "1.0.0"}`
- `GET /api/sum?a=2&b=3` — сумма двух чисел: `{"result": 5.0}`

## Локальный запуск
```bash
python -m venv .venv
.venv\Scripts\activate          # Linux/macOS: source .venv/bin/activate
pip install -r requirements-dev.txt
flake8 .                        # проверка стиля
pytest -v                       # unit-тесты
python run.py                   # http://localhost:5000/health
```

## CI/CD
Workflow `.github/workflows/ci-cd.yml` запускается на `push` и `pull_request` в `main`:
1. **lint** — flake8;
2. **test** — pytest на Python 3.11, 3.12, 3.13 (матрица), отчёт JUnit сохраняется как артефакт.
