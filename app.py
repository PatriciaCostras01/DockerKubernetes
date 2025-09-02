from flask import Flask

app = Flask(__name__)

@app.get("/")
def index():
    return "Hello World from Flask in Docker!", 200

@app.get("/healthz")
def healthz():
    return {"status": "ok"}, 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
