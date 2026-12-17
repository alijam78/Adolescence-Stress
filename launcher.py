
import os
import sys
import threading
import time
import urllib.request

# Handle normal Python execution and PyInstaller packaging
if getattr(sys, "frozen", False):
    BASE_DIR = sys._MEIPASS
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

sys.path.insert(0, BASE_DIR)

os.environ.setdefault(
    "DJANGO_SETTINGS_MODULE",
    "stress_project.settings"
)

# Keep database and application data persistent
if getattr(sys, "frozen", False):
    DATA_DIR = os.path.join(
        os.environ.get("LOCALAPPDATA", os.path.expanduser("~")),
        "MindWell"
    )
else:
    DATA_DIR = BASE_DIR

os.makedirs(DATA_DIR, exist_ok=True)

os.environ["MINDWELL_DATA_DIR"] = DATA_DIR


def start_django():
    import django

    django.setup()

    from django.core.management import call_command

    call_command(
        "migrate",
        verbosity=0,
        interactive=False
    )

    call_command(
        "runserver",
        "127.0.0.1:8000",
        use_reloader=False,
        verbosity=0
    )


def wait_for_server():
    url = "http://127.0.0.1:8000/"

    for attempt in range(60):
        try:
            urllib.request.urlopen(url, timeout=2)
            return True
        except Exception:
            time.sleep(1)

    return False


def main():
    import webview

    server_thread = threading.Thread(
        target=start_django,
        daemon=True
    )

    server_thread.start()

    if not wait_for_server():
        raise RuntimeError(
            "MindWell server failed to start. Check Django settings."
        )

    webview.create_window(
        "MindWell - Adolescent Stress System",
        "http://127.0.0.1:8000/",
        width=1200,
        height=800,
        min_size=(900, 600),
        background_color="#f5f8fa"
    )

    webview.start()


if __name__ == "__main__":
    main()
