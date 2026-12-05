# Flask-сайт «Візитка»

Міні-сайт з трьома основними сторінками, динамічними сторінками проєктів і JSON API.

## Запуск

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe app.py
```

Після запуску сайт буде доступний за адресою `http://127.0.0.1:5000`.

## Маршрути

- `/` — головна сторінка;
- `/about` — інформація про авторку;
- `/skills` — навички;
- `/project/<int:id>` — деталі проєкту. Для невідомого ID повертає 404 і текст «Проєкт не знайдено»;
- `/api/me` — дані у форматі JSON.
