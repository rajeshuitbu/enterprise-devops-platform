from flask import Flask
import socket

app = Flask(__name__)

@app.route("/")
def home():
    return f"""
    <h2>Enterprise DevOps Platform</h2>

    <p>Application Running Successfully - #build3</p>

    <p>Hostname: {socket.gethostname()}</p>
    """

@app.route("/health")
def health():
    return {"status":"UP"}

if __name__ == "__main__":
    app.run(host="0.0.0.0",port=5000)
