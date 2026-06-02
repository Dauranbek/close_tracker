"""
Запуск трекера закрытия месяца локально
Использование: python run_tracker.py

Для публикации на GitHub Pages:
1. Откройте Settings репозитория -> Pages
2. Build and deployment -> Branch: main, Folder: / (root)
3. HTML файл будет доступен по: https://Dauranbek.github.io/close_tracker/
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
print(f"Трекер (локально): http://localhost:{PORT}/{FILE}")
print(f"Трекер (GitHub Pages): https://Dauranbek.github.io/close_tracker/")
print("Нажмите Ctrl+C чтобы остановить\n")

threading.Thread(target=open_browser, daemon=True).start()

with http.server.HTTPServer(("", PORT), Handler) as httpd:
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nСервер остановлен.")
