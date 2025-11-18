from flask import Flask, render_template, jsonify, request, redirect
import socket
import datetime

app = Flask(__name__)

logs = []
def add_log(msg):
    logs.append(f"[{datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] {msg}")

def get_local_ip():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return "127.0.0.1"

add_log("Consola inicializada correctamente.")

GOOGLE_DOC_LINK = "https://docs.google.com/document/d/1apMu993VRSPlGMAjICZ89OcHR5K9X8OAuKjD9vbz3Fo/edit?usp=sharing"  

@app.route("/")
def index():
    host_url = request.host_url  
    return render_template(
        "index.html",
        alumno="Salvador Sánchez",
        profesor="Ariel Dellafiore",
        materia="Redes",
        titulo="Hola Mundo - Servidor local y apertura de puertos",
        google_doc_link=GOOGLE_DOC_LINK,
        host_url=host_url,
        local_ip=get_local_ip(),
    )

@app.route("/logs")
def view_logs():
    return render_template("logs.html", logs=logs)

@app.route("/status")
def status():
    return jsonify({
        "status": "running",
        "local_ip": get_local_ip(),
        "host_url": request.host_url,
        "time": datetime.datetime.now().isoformat()
    })

@app.route("/add-log", methods=["POST"])
def add_log_route():
    payload = request.json or {}
    msg = payload.get("msg", "mensaje sin texto")
    add_log(msg)
    return jsonify({"ok": True})

if __name__ == "__main__":
    port = 4040
    add_log(f"Servidor arrancando en puerto {port}")
    app.run(host="0.0.0.0", port=port, debug=False)
