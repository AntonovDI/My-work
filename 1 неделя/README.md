# FastAPI Service — Неделя 1

Минимальный веб-сервис на базе FastAPI, созданный в рамках первого учебного задания. Приложение проверяет статус работы сервера и умеет удваивать переданное число.

## Установка и запуск

1. **Клонируйте репозиторий и перейдите в папку проекта:**
   ```bash
   git clone <ссылка-на-твой-репозиторий>
   cd <название-папки>
   ```

2. **Создайте и активируйте виртуальное окружение:**
   * **macOS / Linux:**
     ```bash
     python3 -m venv venv
     source venv/bin/activate
     ```
   * **Windows:**
     ```bash
     python -m venv venv
     venv\Scripts\activate
     ```

3. **Установите зависимости:**
   ```bash
   pip install fastapi uvicorn
   ```

4. **Запустите сервер:**
   ```bash
   uvicorn main:app --reload
   ```
   После запуска интерактивная документация Swagger будет доступна по адресу: `http://127.0.0`

## Примеры запросов

### 1. Проверка статуса (`GET /health`)
**Запрос:**
```bash
curl http://127.0.0
```
**Ответ:**
```json
{"status": "ok"}
```

### 2. Умножение числа на 2 (`POST /predict`)
**Запрос:**
```bash
curl -X POST "http://127.0.0" \
     -H "Content-Type: application/json" \
     -d '{"x": 5}'
```
**Ответ:**
```json
{"y": 10}
```
