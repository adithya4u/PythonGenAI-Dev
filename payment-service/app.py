from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route("/health")
def health():
    return {"status": "ok"}

@app.route("/process", methods=["POST"])
def process():
    data = request.json
    return {
        "message": "Processed successfully",
        "input": data
    }

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)