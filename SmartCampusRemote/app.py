# Smart Campus Remote
# Aplikasi Web Flask untuk mengendalikan aplikasi di laptop Windows lewat smartphone.
#
# Catatan penting:
# - Aplikasi akan dibuka di laptop target yang menjalankan server.
# - Smartphone harus berada pada WiFi yang sama agar bisa mengakses IP lokal server.
# - Untuk membuka aplikasi, kita gunakan `os.startfile()` dan beberapa perintah PATH Windows.

import os
import subprocess
import platform
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# ----------------------------
# Konfigurasi aplikasi target
# ----------------------------
# Map nama aplikasi -> cara membukanya.
# Kita buat beberapa opsi agar lebih tahan terhadap variasi instalasi.

APP_ACTIONS = {
    # Google Chrome
    "chrome": {
        "label": "Google Chrome",
        # startfile lebih sederhana jika path tersedia; fallback ke command
        "paths": [
            r"C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
            r"C:\\Program Files (x86)\\Google\\Chrome\\Application\\chrome.exe",
        ],
        "command": "chrome",
        "fallback_url": "https://www.google.com"
    },

    # Microsoft Word
    "word": {
        "label": "Microsoft Word",
        "paths": [
            r"C:\\Program Files\\Microsoft Office\\root\\Office16\\WINWORD.EXE",
            r"C:\\Program Files (x86)\\Microsoft Office\\root\\Office16\\WINWORD.EXE",
        ],
        "command": "winword"
    },

    # WhatsApp Desktop
    "whatsapp": {
        "label": "WhatsApp Desktop",
        "paths": [
            r"C:\\Users\\%USERNAME%\\AppData\\Local\\WhatsApp\\WhatsApp.exe",
            r"C:\\Program Files\\WhatsApp\\WhatsApp.exe",
            r"C:\\Program Files (x86)\\WhatsApp\\WhatsApp.exe",
        ],
        "command": "whatsapp"
    },

    # Spotify
    "spotify": {
        "label": "Spotify",
        "paths": [
            r"C:\\Users\\%USERNAME%\\AppData\\Roaming\\Spotify\\Spotify.exe",
            r"C:\\Program Files\\Spotify\\Spotify.exe",
            r"C:\\Program Files (x86)\\Spotify\\Spotify.exe",
        ],
        "command": "spotify"
    },

    # File Explorer
    "explorer": {
        "label": "File Explorer",
        # Explorer Windows: kita panggil dengan perintah khusus.
        "command": "explorer"
    },

    # Visual Studio Code
    "vscode": {
        "label": "Visual Studio Code",
        "paths": [
            r"C:\\Users\\%USERNAME%\\AppData\\Local\\Programs\\Microsoft VS Code\\Code.exe",
            r"C:\\Program Files\\Microsoft VS Code\\Code.exe",
            r"C:\\Program Files (x86)\\Microsoft VS Code\\Code.exe",
        ],
        "command": "code"
    },
}


def _resolve_path(template_path: str) -> str:
    """Ganti placeholder %USERNAME% agar cocok dengan user Windows aktif."""
    return template_path.replace("%USERNAME%", os.environ.get("USERNAME", ""))


def _try_open_by_paths(paths: list[str]) -> tuple[bool, str]:
    """Coba buka file yang path-nya ada di disk."""
    for p in paths:
        resolved = _resolve_path(p)
        if os.path.exists(resolved):
            # startfile hanya tersedia di Windows.
            os.startfile(resolved)  # type: ignore[attr-defined]
            return True, f"Dibuka dari path: {resolved}"
    return False, "Tidak menemukan executable pada path yang disediakan."


def _try_open_by_command(command: str) -> tuple[bool, str]:
    """Coba jalankan perintah (butuh PATH/alias yang tersedia di sistem)."""
    # Untuk explorer cukup pakai startfile juga, tapi di sini kita pakai subprocess sebagai fallback.
    try:
        # shell=True membantu karena beberapa aplikasi dipanggil sebagai command.
        subprocess.Popen(command, shell=True)
        return True, f"Dijalankan dengan command: {command}"
    except Exception as e:
        return False, f"Gagal menjalankan command: {command}. Error: {e}"


def open_app(app_key: str) -> tuple[bool, str]:
    """Buka aplikasi berdasarkan key (mis: chrome, word, dll)."""
    app_key = (app_key or "").strip().lower()
    if app_key not in APP_ACTIONS:
        return False, f"Aplikasi tidak dikenal: {app_key}"

    actions = APP_ACTIONS[app_key]

    if platform.system().lower() != "windows":
        return False, "Aplikasi ini hanya didesain untuk Windows."

    # 1) Coba path executable
    paths = actions.get("paths") or []
    ok, msg = _try_open_by_paths(paths)
    if ok:
        return True, msg

    # 2) Fallback command
    command = actions.get("command")
    if command:
        ok2, msg2 = _try_open_by_command(command)
        if ok2:
            # Chrome kadang membutuhkan URL untuk benar-benar membuka tab
            if app_key == "chrome" and actions.get("fallback_url"):
                # Kita coba membuka URL menggunakan startfile chrome lagi.
                try:
                    subprocess.Popen(
                        [command, actions["fallback_url"]],
                        shell=False,
                    )
                except Exception:
                    pass
            return True, msg2
        return False, msg2

    return False, "Tidak ada cara membuka aplikasi yang valid."


@app.route('/')
def home():
    """Halaman utama: menampilkan grid tombol aplikasi."""
    apps = [
        ("chrome", APP_ACTIONS["chrome"]["label"]),
        ("word", APP_ACTIONS["word"]["label"]),
        ("whatsapp", APP_ACTIONS["whatsapp"]["label"]),
        ("spotify", APP_ACTIONS["spotify"]["label"]),
        ("explorer", APP_ACTIONS["explorer"]["label"]),
        ("vscode", APP_ACTIONS["vscode"]["label"]),
    ]
    return render_template('index.html', apps=apps)


@app.route('/open_app', methods=['POST'])
def open_app_route():
    """Endpoint menerima request dari tombol frontend untuk membuka aplikasi."""
    data = request.get_json(silent=True) or {}
    app_key = data.get('app', '')

    ok, message = open_app(app_key)

    status = "success" if ok else "error"
    return jsonify({
        "status": status,
        "app": app_key,
        "message": message,
    })


@app.route('/health')
def health():
    """Endpoint sederhana untuk cek server hidup."""
    return jsonify({"status": "ok"})


if __name__ == '__main__':
    # host=0.0.0.0 supaya bisa diakses dari perangkat lain pada jaringan lokal.
    app.run(host='0.0.0.0', port=5000, debug=False, threaded=True)

