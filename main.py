from flask import Flask

app = Flask(__name__)

@app.route("/chao", methods=["GET"])
def chao():
    return "chao", 200


@app.route("/live", methods=["GET"])
def liveness():
    return "ok", 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)