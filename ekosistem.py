import atexit
import os
import subprocess
import threading
import time

from flask import Flask, jsonify, render_template_string, request

app = Flask(__name__)

chat_messages = []
kiwix_process = None
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="tr">
<head>
    <meta charset="UTF-8">
    <title>Yerel Mesh ve Bilgi Ekosistemi</title>
    <style>
        body { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; margin: 0; padding: 20px; background: #f4f4f9; color: #333; }
        header { background: #2c3e50; color: white; padding: 15px; text-align: center; border-radius: 5px; }
        .container { display: flex; gap: 20px; margin-top: 20px; }
        .card { flex: 1; background: white; padding: 20px; border-radius: 5px; box-shadow: 0 2px 5px rgba(0,0,0,0.1); }
        h2 { border-bottom: 2px solid #eee; padding-bottom: 10px; color: #2c3e50; }
        .chat-box { height: 300px; border: 1px solid #ddd; overflow-y: auto; padding: 10px; background: #fafafa; margin-bottom: 10px; border-radius: 4px; }
        .chat-msg { margin-bottom: 8px; padding: 5px; border-bottom: 1px dashed #eee; }
        input[type="text"] { width: 70%; padding: 10px; border: 1px solid #ddd; border-radius: 4px; }
        button { padding: 10px 15px; background: #3498db; color: white; border: none; border-radius: 4px; cursor: pointer; font-weight: bold; }
        button:hover { background: #2980b9; }
        iframe { width: 100%; height: 380px; border: 1px solid #ddd; border-radius: 4px; }
        .info { font-size: 0.9em; color: #666; margin-bottom: 10px; }
    </style>
</head>
<body>
    <header>
        <h1>🌐 Yerel Bilgi ve İletişim Ekosistemi</h1>
        <p>Çevrimdışı Wikipedia ve Yerel Ağ Sohbet Portalı</p>
    </header>

    <div class="container">
        <div class="card">
            <h2>💬 Yerel Sohbet</h2>
            <div class="chat-box" id="chat-messages"></div>
            <div style="margin-bottom: 10px;">
                <input type="text" id="username" placeholder="Adınız" style="width: 25%;" value="Telsizci">
            </div>
            <input type="text" id="message" placeholder="Mesajınızı yazın..." onkeydown="if(event.key==='Enter') sendMessage()">
            <button onclick="sendMessage()">Gönder</button>
        </div>

        <div class="card">
            <h2>📚 Çevrimdışı Kütüphane (Kiwix)</h2>
            <p class="info">Kiwix yerel sunucu üzerinden çalışmaktadır.</p>
            <iframe id="kiwix-frame" title="Kiwix Kütüphane"></iframe>
        </div>
    </div>

    <script>
        window.addEventListener('DOMContentLoaded', () => {
            const currentHost = window.location.hostname;
            document.getElementById('kiwix-frame').src = `http://${currentHost}:8080`;
        });

        function loadMessages() {
            fetch('/get_messages')
                .then(response => response.json())
                .then(data => {
                    const chatBox = document.getElementById('chat-messages');
                    chatBox.replaceChildren();
                    data.forEach(msg => {
                        const messageElement = document.createElement('div');
                        messageElement.className = 'chat-msg';

                        const usernameElement = document.createElement('b');
                        usernameElement.textContent = `${msg.user}: `;
                        messageElement.append(usernameElement, document.createTextNode(msg.text));
                        chatBox.appendChild(messageElement);
                    });
                    chatBox.scrollTop = chatBox.scrollHeight;
                });
        }

        function sendMessage() {
            const user = document.getElementById('username').value;
            const text = document.getElementById('message').value;
            if (!text.trim()) return;

            fetch('/send_message', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ user: user, text: text })
            }).then(() => {
                document.getElementById('message').value = '';
                loadMessages();
            });
        }

        setInterval(loadMessages, 2000);
        loadMessages();
    </script>
</body>
</html>
"""


@app.route("/")
def index():
    return render_template_string(HTML_TEMPLATE)


@app.route("/get_messages")
def get_messages():
    return jsonify(chat_messages)


@app.route("/send_message", methods=["POST"])
def send_message():
    data = request.get_json()
    if data and "user" in data and "text" in data:
        chat_messages.append({"user": data["user"], "text": data["text"]})
        del chat_messages[:-200]
        return jsonify({"status": "success"})
    return jsonify({"status": "error"}), 400


def stop_kiwix_server():
    """Kiwix sürecini uygulama kapanırken temiz şekilde durdurur."""
    if kiwix_process is None or kiwix_process.poll() is not None:
        return

    try:
        kiwix_process.terminate()
    except ProcessLookupError:
        return
    try:
        kiwix_process.wait(timeout=5)
    except subprocess.TimeoutExpired:
        kiwix_process.kill()
        kiwix_process.wait()


atexit.register(stop_kiwix_server)


def start_kiwix_server():
    """Kiwix sunucusunu arka planda otomatik başlatır."""
    global kiwix_process

    executable_name = "kiwix-serve.exe" if os.name == "nt" else "kiwix-serve"
    executable_path = os.path.join(BASE_DIR, executable_name)
    zim_path = os.path.join(BASE_DIR, "kutuphane.zim")
    port = "8080"

    if not os.path.exists(executable_path):
        print(f"❌ HATA: '{executable_name}' dosyası şu klasörde bulunamadı:\n📁 {BASE_DIR}")
        return

    if not os.path.exists(zim_path):
        print(f"❌ HATA: 'kutuphane.zim' dosyası şu klasörde bulunamadı:\n📁 {BASE_DIR}")
        return

    print(f"🚀 Kiwix sunucusu başlatılıyor ({executable_name} -> Port {port})...")
    try:
        kiwix_process = subprocess.Popen([executable_path, "--port", port, zim_path])
    except OSError as error:
        print(f"❌ Kiwix sunucusu başlatılamadı: {error}")


if __name__ == "__main__":
    server_thread = threading.Thread(target=start_kiwix_server, daemon=True)
    server_thread.start()

    time.sleep(1)

    print("\n============================================================")
    print("🌐 YEREL AĞ EKOSİSTEMİ AKTİF! 💬")
    print("============================================================")
    print("Bu bilgisayardan giriş için: http://localhost:5000")
    print("Ağdaki diğer cihazlardan giriş için (örnek): http://<IP_ADRESINIZ>:5000")
    print("------------------------------------------------------------\n")

    app.run(host="0.0.0.0", port=5000, debug=False)
