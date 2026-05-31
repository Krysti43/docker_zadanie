import os
from flask import Flask, request, render_template_string
import mysql.connector

app = Flask(__name__)

EVENTS = [
    "Koncert orkiestry",
    "Warsztaty muzyczne",
    "Spotkanie organizacyjne"
]

HTML = """
<!doctype html>
<html lang="pl">
<head>
    <meta charset="utf-8">
    <title>Zapisy na wydarzenie</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 40px; background: #f4f4f4; }
        .box { background: white; padding: 25px; max-width: 520px; border-radius: 8px; }
        input, select, button { width: 100%; padding: 10px; margin-top: 8px; margin-bottom: 14px; }
        .ok { color: green; }
        .err { color: red; }
    </style>
</head>
<body>
<div class="box">
    <h1>Zapisy na wydarzenie</h1>

    {% if message %}
        <p class="{{ message_class }}">{{ message }}</p>
    {% endif %}

    <form method="post">
        <label>Hasło dostępu:</label>
        <input type="password" name="password" required>

        <label>Imię i nazwisko:</label>
        <input type="text" name="name" required>

        <label>Wydarzenie:</label>
        <select name="event" required>
            {% for event in events %}
                <option value="{{ event }}">{{ event }}</option>
            {% endfor %}
        </select>

        <button type="submit">Zapisz się</button>
    </form>
</div>
</body>
</html>
"""


def get_connection():
    return mysql.connector.connect(
        host=os.getenv("MYSQL_HOST", "db"),
        user=os.getenv("MYSQL_USER", "root"),
        password=os.getenv("MYSQL_PASSWORD", "root"),
        database=os.getenv("MYSQL_DATABASE", "zapisy_db")
    )


@app.route("/", methods=["GET", "POST"])
def index():
    message = None
    message_class = "ok"

    if request.method == "POST":
        password = request.form.get("password")
        name = request.form.get("name")
        event = request.form.get("event")

        if password != os.environ.get("APP_PASSWORD", "haslo123"):
            message = "Błędne hasło."
            message_class = "err"
        elif event not in EVENTS:
            message = "Wybrano niepoprawne wydarzenie."
            message_class = "err"
        else:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO registrations (name, event_name) VALUES (%s, %s)",
                (name, event)
            )
            conn.commit()
            cursor.close()
            conn.close()
            message = "Zapis został dodany do bazy danych."
            message_class = "ok"

    return render_template_string(
        HTML,
        events=EVENTS,
        message=message,
        message_class=message_class
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
