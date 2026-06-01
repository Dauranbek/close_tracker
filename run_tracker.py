"""
Запуск трекера закрытия месяца
Использование: python run_tracker.py
"""
import http.server
import webbrowser
import os
import threading

# Переходим в папку где лежит этот скрипт
script_dir = os.path.dirname(os.path.abspath(__file__))
os.chdir(script_dir)

PORT = 8000
FILE = "close_tracker.html"

# Проверяем что HTML файл существует
if not os.path.exists(FILE):
    print(f"ОШИБКА: файл {FILE} не найден в папке {script_dir}")
    print("Убедитесь что close_tracker.html и run_tracker.py лежат в одной папке.")
    input("Нажмите Enter для выхода...")
    exit(1)

class Handler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass

def open_browser():
    import time
    time.sleep(0.8)
    webbrowser.open(f"http://localhost:{PORT}/{FILE}")

print(f"Папка: {script_dir}")
print(f"Трекер: http://localhost:{PORT}/{FILE}")
print("Нажмите Ctrl+C чтобы остановить\n")

threading.Thread(target=open_browser, daemon=True).start()

with http.server.HTTPServer(("", PORT), Handler) as httpd:
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nСервер остановлен.")
